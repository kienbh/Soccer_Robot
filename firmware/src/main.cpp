// VJU-BCSE Soccer Robot - low-level firmware
// One source for Arduino Uno/Nano/Mega, ESP32 and STM32 (VJU-BCSE control shield).
// The board profile is chosen in platformio.ini (-D BOARD_xxx).
//
// What this firmware does:
//   * turns body-velocity commands from the host into four wheel PWM signals
//   * runs the dribbler motor and fires the solenoid kicker (with pulse and cooldown limits)
//   * stops every motor when the host goes quiet (COMMAND_TIMEOUT_MS) or the battery is low
//   * reports battery voltage, wheel duties and ultrasonic distances on request ("$?")
// Protocol: docs/protocol.md
#include <Arduino.h>
#include "config.h"
#include "soccer/Kinematics.h"
#include "soccer/Motor.h"
#include "soccer/Protocol.h"

#if defined(BOARD_UNO)
#include "boards/uno_l298n.h"
#elif defined(BOARD_MEGA)
#include "boards/mega_l298n.h"
#elif defined(BOARD_ESP32)
#include "boards/esp32_tb6612.h"
#elif defined(BOARD_BLUEPILL)
#include "boards/bluepill_l298n.h"
#elif defined(BOARD_SHIELD)
#include "boards/bluepill_shield.h"
#else
#error "Select a board profile with -D BOARD_UNO / BOARD_MEGA / BOARD_ESP32 / BOARD_BLUEPILL / BOARD_SHIELD"
#endif

using namespace soccer;

#ifdef DRIVE_MECANUM
static const Drive DRIVE = Drive::Mecanum4;
#else
static const Drive DRIVE = Drive::Omni4X;
#endif

static Motor wheels[4];
static Motor dribbler;
static Parser parser;

static uint32_t lastCommandMs = 0;     // when the last motion command arrived
static uint32_t motionTimeoutMs = COMMAND_TIMEOUT_MS;
static uint32_t kickEndMs = 0, lastKickMs = 0;
static bool kicking = false;
static float batteryV = 0;
static bool batteryLow = false;
static float wheelDuty[4] = {0, 0, 0, 0};
static float dribblerDuty = 0;

#if SONAR_COUNT > 0
static uint16_t sonarCm[SONAR_COUNT];
static uint8_t sonarNext = 0;
static uint32_t sonarLastMs = 0;
#endif

// ---------------------------------------------------------------------------------------
static void applyWheels(const float duty[4]) {
  for (int i = 0; i < 4; ++i) {
    wheelDuty[i] = clamp1(duty[i]) * SPEED_LIMIT;
    wheels[i].set(batteryLow ? 0 : wheelDuty[i]);
  }
}

static void stopAll() {
  const float zero[4] = {0, 0, 0, 0};
  applyWheels(zero);
  dribblerDuty = 0;
  dribbler.set(0);
}

static void kick(uint32_t ms, Stream &io) {
  const uint32_t now = millis();
  if (ms == 0) ms = KICK_DEFAULT_MS;
  if (ms > KICK_MAX_MS) ms = KICK_MAX_MS;
  if (kicking || now - lastKickMs < KICK_COOLDOWN_MS) { io.println(F("ERR kicker cooling down")); return; }
  if (batteryLow) { io.println(F("ERR battery low")); return; }
  digitalWrite(KICKER_PIN, HIGH);
  kicking = true;
  kickEndMs = now + ms;
  lastKickMs = now;
}

static void readBattery() {
#ifdef BATTERY_PIN
  const float v = analogRead(BATTERY_PIN) * (ADC_REF_V / ADC_MAX) * BATTERY_DIVIDER;
  batteryV = batteryV == 0 ? v : batteryV * 0.9f + v * 0.1f;   // light smoothing
  // A reading near 0 V means "powered from USB only": don't treat that as a flat battery.
  if (BATTERY_CUTOFF_V > 0 && batteryV > 3.0f) {
    if (!batteryLow && batteryV < BATTERY_CUTOFF_V) { batteryLow = true; stopAll(); }
    else if (batteryLow && batteryV > BATTERY_CUTOFF_V + 0.4f) batteryLow = false;   // hysteresis
  }
#endif
}

#if SONAR_COUNT > 0
// One sensor per 30 ms so the main loop never blocks for long; 25 ms echo timeout ~ 4 m.
static void pollSonar() {
  const uint32_t now = millis();
  if (now - sonarLastMs < 30) return;
  sonarLastMs = now;
  const uint8_t i = sonarNext;
  sonarNext = (sonarNext + 1) % SONAR_COUNT;
  digitalWrite(SONAR_TRIG[i], LOW);
  delayMicroseconds(2);
  digitalWrite(SONAR_TRIG[i], HIGH);
  delayMicroseconds(10);
  digitalWrite(SONAR_TRIG[i], LOW);
  const uint32_t us = pulseIn(SONAR_ECHO[i], HIGH, 25000UL);
  sonarCm[i] = us ? (uint16_t)(us / 58UL) : 0;   // 0 = no echo
}
#endif

static void printStatus(Stream &io) {
  io.print(F("T bat="));
  io.print(batteryV, 2);
  io.print(batteryLow ? F(" low=1") : F(" low=0"));
  io.print(F(" wheels="));
  for (int i = 0; i < 4; ++i) { io.print(wheelDuty[i], 2); io.print(i < 3 ? ',' : ' '); }
  io.print(F("drib="));
  io.print(dribblerDuty, 2);
  io.print(F(" kick_ready="));
  io.print(!kicking && millis() - lastKickMs >= KICK_COOLDOWN_MS ? 1 : 0);
#if SONAR_COUNT > 0
  io.print(F(" sonar_cm="));
  for (int i = 0; i < SONAR_COUNT; ++i) { io.print(sonarCm[i]); if (i < SONAR_COUNT - 1) io.print(','); }
#endif
  io.println();
}

static void handle(const Command &c, Stream &io) {
  const uint32_t now = millis();
  switch (c.type) {
    case CmdType::Drive: {
      const WheelCmd w = mixWheels(DRIVE, clamp1(c.v[0]), clamp1(c.v[1]), clamp1(c.v[2]), SPIN_WEIGHT);
      applyWheels(w.w);
      lastCommandMs = now;
      motionTimeoutMs = c.legacy ? LEGACY_HOLD_MS : COMMAND_TIMEOUT_MS;
      break;
    }
    case CmdType::Wheels:
      applyWheels(c.v);
      lastCommandMs = now;
      motionTimeoutMs = COMMAND_TIMEOUT_MS;
      break;
    case CmdType::Dribbler:
      dribblerDuty = clamp1(c.v[0]);
      dribbler.set(batteryLow ? 0 : dribblerDuty);
      lastCommandMs = now;
      motionTimeoutMs = c.legacy ? LEGACY_HOLD_MS * 4 : COMMAND_TIMEOUT_MS;
      break;
    case CmdType::Kick:
      kick((uint32_t)(c.v[0] > 0 ? c.v[0] : 0), io);
      break;
    case CmdType::TestWheel: {
      const int i = (int)c.v[0];
      if (i < 0 || i > 3) { io.println(F("ERR wheel index 0..3")); return; }
      float d[4] = {0, 0, 0, 0};
      d[i] = 0.3f / SPEED_LIMIT;
      applyWheels(d);
      lastCommandMs = now;
      motionTimeoutMs = 1000;
      break;
    }
    case CmdType::Stop: stopAll(); break;
    case CmdType::Status: printStatus(io); return;
    case CmdType::Ping: io.print(F("PONG ")); io.println(F(BOARD_NAME)); return;
    case CmdType::Error: io.print(F("ERR ")); io.println(c.error); return;
    case CmdType::None: return;
  }
  if (c.legacy) io.write(c.letter);   // the 2024 Pi script waits for this 1-byte echo
  else io.println(F("OK"));
}

// ---------------------------------------------------------------------------------------
void setup() {
#if defined(BOARD_NEEDS_JTAG_RELEASE)
  __HAL_RCC_AFIO_CLK_ENABLE();
  __HAL_AFIO_REMAP_SWJ_NOJTAG();      // keep SWD for flashing, release PB3 / PB4 / PA15
#endif
  pinMode(KICKER_PIN, OUTPUT);
  digitalWrite(KICKER_PIN, LOW);      // first thing: the kicker must never fire at boot
#ifdef DRIVER_STBY_PIN
  pinMode(DRIVER_STBY_PIN, OUTPUT);
  digitalWrite(DRIVER_STBY_PIN, HIGH);
#endif
  for (int i = 0; i < 4; ++i) wheels[i].begin(WHEEL_PINS[i]);
  dribbler.begin(DRIBBLER_PINS);
#if SONAR_COUNT > 0
  for (int i = 0; i < SONAR_COUNT; ++i) { pinMode(SONAR_TRIG[i], OUTPUT); pinMode(SONAR_ECHO[i], INPUT); sonarCm[i] = 0; }
#endif
#if defined(BOARD_ESP32)
  analogReadResolution(12);
#elif defined(BOARD_SHIELD) || defined(BOARD_BLUEPILL)
  analogReadResolution(12);
#endif
#if defined(HOST_SERIAL_RX)
  HOST_SERIAL.setRx(HOST_SERIAL_RX);
  HOST_SERIAL.setTx(HOST_SERIAL_TX);
#endif
  HOST_SERIAL.begin(HOST_BAUD);
  HOST_SERIAL.print(F("READY "));
  HOST_SERIAL.println(F(BOARD_NAME));
}

void loop() {
  Command cmd;
  while (HOST_SERIAL.available()) {
    if (parser.feed((char)HOST_SERIAL.read(), cmd)) handle(cmd, HOST_SERIAL);
  }
  const uint32_t now = millis();

  // Safety: the host must keep talking. Silence stops the robot (a crashed laptop,
  // a dropped Wi-Fi link or an unplugged cable must never leave the wheels spinning).
  if (now - lastCommandMs > motionTimeoutMs) {
    bool moving = dribblerDuty != 0;
    for (float d : wheelDuty) moving |= d != 0;
    if (moving) stopAll();
  }
  if (kicking && (int32_t)(now - kickEndMs) >= 0) { digitalWrite(KICKER_PIN, LOW); kicking = false; }

  static uint32_t lastBatteryMs = 0;
  if (now - lastBatteryMs >= 50) { lastBatteryMs = now; readBattery(); }
#if SONAR_COUNT > 0
  pollSonar();
#endif
}
