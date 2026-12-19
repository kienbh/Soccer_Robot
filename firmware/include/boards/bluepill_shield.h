// STM32F103C8T6 on the VJU-BCSE DC Motor Control Shield (KiCad, rev 1.0, 2024-11-11).
// Pins read from hardware/electronics/control-shield/schematic.pdf.
// Six A4950 channels (IN1 = direction, IN2 = PWM), solenoid MOSFET, 4 x SRF05,
// battery sense, UART1 to the Raspberry Pi header.
//
// CHECK BEFORE FIRST POWER: which MOTOR connector (J12, J9-J14...) goes to which wheel
// depends on your harness. Run "$T 0" .. "$T 3" with the wheels off the floor and swap the
// entries below (or set `invert`) until every wheel turns the documented way.
#pragma once
#include "soccer/Motor.h"
#define BOARD_NAME "stm32-control-shield"
// UART1 is remapped to PB7 (RX) / PB6 (TX) on the shield and wired to the Pi header.
#define HOST_SERIAL_RX PB7
#define HOST_SERIAL_TX PB6
#define HOST_SERIAL Serial    // USART1, moved to PB7/PB6 with setRx/setTx in setup()

using soccer::DriverMode;
//                                         mode                    DIR(IN1) PWM(IN2) EN  invert
static const soccer::MotorPins SHIELD_MOTOR[6] = {
    {DriverMode::DirPwmInvert, PA6, PA7, -1, false},    // MOTOR 1  TIM3_CH2
    {DriverMode::DirPwmInvert, PB0, PB1, -1, false},    // MOTOR 2  TIM3_CH4
    {DriverMode::DirPwmInvert, PB10, PB11, -1, false},  // MOTOR 3  TIM2_CH4
    {DriverMode::DirPwmInvert, PB13, PB14, -1, false},  // MOTOR 4  TIM1_CH2N
    {DriverMode::DirPwmInvert, PB15, PA8, -1, false},   // MOTOR 5  TIM1_CH1
    {DriverMode::DirPwmInvert, PA9, PA10, -1, false},   // MOTOR 6  TIM1_CH3
};
static const soccer::MotorPins WHEEL_PINS[4] = {SHIELD_MOTOR[0], SHIELD_MOTOR[1], SHIELD_MOTOR[2], SHIELD_MOTOR[3]};
static const soccer::MotorPins DRIBBLER_PINS = SHIELD_MOTOR[4];
#define KICKER_PIN PB12          // "RELAY" net -> MMBT3904 -> SUD08P06 high-side switch
#define BATTERY_PIN PA1          // ADC_BAT, divider R10 47k / R11 4.7k
#define BATTERY_DIVIDER 11.0f
#define ADC_REF_V 3.3f
#define ADC_MAX 4095.0f
#define SONAR_COUNT 4
static const int16_t SONAR_TRIG[4] = {PA4, PB3, PB5, PA2};   // SRF05 #1..#4 (through TXS0108E)
static const int16_t SONAR_ECHO[4] = {PA5, PB4, PA15, PA3};
#define BOARD_NEEDS_JTAG_RELEASE 1  // PB3, PB4, PA15 are JTAG pins: keep SWD, free the rest
