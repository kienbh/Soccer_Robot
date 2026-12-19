// ESP32 DevKitC (WROOM-32) + three TB6612FNG modules (or L298N).
// Pins avoid the flash pins (6-11), the input-only pins (34-39) and boot-strapping pins
// that are pulled high at reset, so no motor or the kicker twitches during boot.
#pragma once
#include "soccer/Motor.h"
#define BOARD_NAME "esp32-tb6612"
#define HOST_SERIAL Serial  // USB. Wi-Fi / BLE gamepad control is on the roadmap.

using soccer::DriverMode;
static const soccer::MotorPins WHEEL_PINS[4] = {
    {DriverMode::InInEn, 26, 33, 25, false},  // FL  AIN1 AIN2 PWMA (driver 1)
    {DriverMode::InInEn, 21, 22, 32, false},  // FR  BIN1 BIN2 PWMB (driver 1)
    {DriverMode::InInEn, 14, 27, 13, false},  // RL  AIN1 AIN2 PWMA (driver 2)
    {DriverMode::InInEn, 16, 17, 4, false},   // RR  BIN1 BIN2 PWMB (driver 2)
};
static const soccer::MotorPins DRIBBLER_PINS = {DriverMode::InInEn, 19, 5, 18, false};  // driver 3
#define DRIVER_STBY_PIN 23       // TB6612 STBY, all three drivers; leave unconnected for L298N
#define KICKER_PIN 2             // MOSFET gate with a 10k pull-down (GPIO2 is low during boot)
#define BATTERY_PIN 36           // VP, input only
#define BATTERY_DIVIDER 11.0f
#define ADC_REF_V 3.3f
#define ADC_MAX 4095.0f
#define SONAR_COUNT 0
