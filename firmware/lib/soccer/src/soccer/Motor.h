// Motor.h - one DC motor channel behind any common H-bridge module.
#pragma once
#include <Arduino.h>

namespace soccer {

// How the H-bridge is wired to the microcontroller.
enum class DriverMode : uint8_t {
  // IN1 + IN2 set direction, EN gets PWM.            L298N, TB6612FNG (tie STBY high)
  InInEn,
  // IN1 = direction level, IN2 = PWM; when IN1 is high the PWM is inverted
  // (forward/brake). One PWM pin per motor.          A4950 (VJU-BCSE control shield), DRV8871, L298N with EN jumpered
  DirPwmInvert,
  // IN1 = PWM forward, IN2 = PWM reverse.            DRV8833, L9110S, BTS7960 (RPWM/LPWM)
  PwmPwm,
  // Not fitted.
  None,
};

struct MotorPins {
  DriverMode mode;
  int16_t a;     // IN1 / DIR / RPWM   (int16: STM32 pin numbers go above 127)
  int16_t b;     // IN2 / PWM / LPWM
  int16_t en;    // EN (InInEn only), else -1
  bool invert;   // flip direction in software instead of re-crimping wires
};

class Motor {
 public:
  void begin(const MotorPins &p) {
    p_ = p;
    if (p_.mode == DriverMode::None) return;
    pinMode(p_.a, OUTPUT);
    pinMode(p_.b, OUTPUT);
    if (p_.en >= 0) pinMode(p_.en, OUTPUT);
    set(0);
  }

  // duty in [-1, 1]; values below the dead band are treated as 0.
  void set(float duty) {
    if (p_.mode == DriverMode::None) return;
    if (p_.invert) duty = -duty;
    if (duty > 1) duty = 1;
    if (duty < -1) duty = -1;
    const bool fwd = duty >= 0;
    const int pwm = (int)(fabsf(duty) * 255.0f + 0.5f);
    switch (p_.mode) {
      case DriverMode::InInEn:
        digitalWrite(p_.a, pwm && fwd ? HIGH : LOW);
        digitalWrite(p_.b, pwm && !fwd ? HIGH : LOW);
        analogWrite(p_.en, pwm);
        break;
      case DriverMode::DirPwmInvert:
        digitalWrite(p_.a, fwd ? HIGH : LOW);
        analogWrite(p_.b, fwd ? 255 - pwm : pwm);
        break;
      case DriverMode::PwmPwm:
        analogWrite(p_.a, fwd ? pwm : 0);
        analogWrite(p_.b, fwd ? 0 : pwm);
        break;
      case DriverMode::None:
        break;
    }
    duty_ = duty;
  }

  float duty() const { return p_.invert ? -duty_ : duty_; }

 private:
  MotorPins p_{DriverMode::None, -1, -1, -1, false};
  float duty_ = 0;
};

}  // namespace soccer
