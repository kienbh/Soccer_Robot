// Arduino Mega 2560 + three L298N (or TB6612FNG) modules + up to four HC-SR04 / SRF05.
#pragma once
#include "soccer/Motor.h"
#define BOARD_NAME "mega-l298n"
#define HOST_SERIAL Serial  // USB. Serial1 (pins 18/19) also works but needs a 5 V <-> 3.3 V level shifter for a Raspberry Pi.

using soccer::DriverMode;
static const soccer::MotorPins WHEEL_PINS[4] = {
    {DriverMode::InInEn, 22, 23, 2, false},  // FL
    {DriverMode::InInEn, 24, 25, 3, false},  // FR
    {DriverMode::InInEn, 26, 27, 4, false},  // RL
    {DriverMode::InInEn, 28, 29, 5, false},  // RR
};
static const soccer::MotorPins DRIBBLER_PINS = {DriverMode::InInEn, 30, 31, 6, false};
#define KICKER_PIN 7
#define BATTERY_PIN A0
#define BATTERY_DIVIDER 11.0f
#define ADC_REF_V 5.0f
#define ADC_MAX 1023.0f
#define SONAR_COUNT 4
static const int16_t SONAR_TRIG[4] = {32, 34, 36, 38};  // front, left, rear, right
static const int16_t SONAR_ECHO[4] = {33, 35, 37, 39};
