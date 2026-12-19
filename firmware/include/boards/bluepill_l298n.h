// STM32F103C8T6 "Blue Pill" + three L298N modules (or TB6612FNG): the module build on an STM32.
// 3.3 V logic: the L298N inputs accept it, and the Raspberry Pi / Jetson UART connects directly.
// Wiring table: hardware/electronics/README.md#stm32-blue-pill--3--l298n
#pragma once
#include "soccer/Motor.h"
#define BOARD_NAME "bluepill-l298n"
#define HOST_SERIAL Serial  // USART1: PA9 = TX -> Pi RX (pin 10), PA10 = RX <- Pi TX (pin 8)

using soccer::DriverMode;
//                                  mode               IN1    IN2   EN(PWM) invert
static const soccer::MotorPins WHEEL_PINS[4] = {
    {DriverMode::InInEn, PB12, PB13, PA0, false},  // FL  driver 1, A
    {DriverMode::InInEn, PB14, PB15, PA1, false},  // FR  driver 1, B
    {DriverMode::InInEn, PA4, PA5, PA2, false},    // RL  driver 2, A
    {DriverMode::InInEn, PB10, PB11, PA3, false},  // RR  driver 2, B
};
static const soccer::MotorPins DRIBBLER_PINS = {DriverMode::InInEn, PA6, PA7, PB0, false};  // driver 3, A
#define KICKER_PIN PB5           // driver 3, B: IN3 (IN4 to GND, ENB jumper on) - see the kicker note
#define BATTERY_PIN PB1          // ADC9, 47k / 4.7k divider
#define BATTERY_DIVIDER 11.0f
#define ADC_REF_V 3.3f
#define ADC_MAX 4095.0f
#define SONAR_COUNT 0
