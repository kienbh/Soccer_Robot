// Arduino Uno / Nano + three L298N (or TB6612FNG) modules.
// Wiring diagram and table: hardware/electronics/README.md#arduino-uno--nano--3--l298n
#pragma once
#include "soccer/Motor.h"
#define BOARD_NAME "uno-l298n"
#define HOST_SERIAL Serial  // USB cable to the Pi / Jetson / PC, or pins 0/1 (Uno TX needs a 5 V -> 3.3 V divider for a Pi)

using soccer::DriverMode;
//                                  mode               IN1  IN2  EN(PWM) invert
static const soccer::MotorPins WHEEL_PINS[4] = {
    {DriverMode::InInEn, 2, 4, 3, false},     // FL
    {DriverMode::InInEn, 7, 8, 5, false},     // FR
    {DriverMode::InInEn, 12, 13, 6, false},   // RL
    {DriverMode::InInEn, A0, A1, 9, false},   // RR
};
static const soccer::MotorPins DRIBBLER_PINS = {DriverMode::InInEn, A2, A3, 10, false};
#define KICKER_PIN 11            // driver 3, B: IN3 (IN4 to GND, ENB jumper on) drives the solenoid, or a MOSFET gate
#define BATTERY_PIN A5           // battery voltage through a divider
#define BATTERY_DIVIDER 11.0f    // (R_top + R_bottom) / R_bottom, e.g. 47k + 4.7k
#define ADC_REF_V 5.0f
#define ADC_MAX 1023.0f
#define SONAR_COUNT 0            // not enough pins on an Uno; use the Mega or STM32 profile
