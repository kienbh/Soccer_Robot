// Kinematics.h - body velocity -> wheel commands for 4-wheel omni (X) and mecanum drives.
//
// Pure C++ (no Arduino dependency) so it can be unit-tested on a PC.
//
// Conventions (same as the simulator):
//   body frame  x = forward (towards the dribbler), y = left, w = counter-clockwise
//   wheel order FL, FR, RL, RR  (front-left, front-right, rear-left, rear-right)
//
// All inputs and outputs are NORMALISED to [-1, 1]:
//   vx = 1  means "full forward speed", w = 1 means "full spin speed".
// Without wheel encoders the firmware cannot know metres per second, so the
// host converts physical units with a calibration factor (see docs/principles.md).
#pragma once
#include <math.h>

namespace soccer {

enum class Drive { Omni4X, Mecanum4 };

struct WheelCmd {
  float w[4];  // FL, FR, RL, RR in [-1, 1]
};

// Positive wheel command for OMNI:   the wheel pushes its contact point along the
//                                    counter-clockwise tangent of the robot body.
// Positive wheel command for MECANUM: the wheel rolls the robot forward.
// If a real wheel spins the other way, set its `invert` flag in the board profile.
inline WheelCmd mixWheels(Drive drive, float vx, float vy, float w, float spinWeight = 1.0f) {
  WheelCmd out{};
  if (drive == Drive::Omni4X) {
    // Wheel mounting angles measured from +x, CCW: FL 45, FR -45, RL 135, RR -135 degrees.
    static const float s = 0.70710678f;  // sin/cos 45 deg
    const float sinA[4] = {s, -s, s, -s};
    const float cosA[4] = {s, s, -s, -s};
    for (int i = 0; i < 4; ++i) out.w[i] = -sinA[i] * vx + cosA[i] * vy + spinWeight * w;
  } else {
    out.w[0] = vx - vy - spinWeight * w;  // FL
    out.w[1] = vx + vy + spinWeight * w;  // FR
    out.w[2] = vx + vy - spinWeight * w;  // RL
    out.w[3] = vx - vy + spinWeight * w;  // RR
  }
  // Keep the direction of travel when a wheel would exceed 100 %: scale all wheels together.
  float peak = 1.0f;
  for (float v : out.w) peak = fmaxf(peak, fabsf(v));
  for (float &v : out.w) v /= peak;
  return out;
}

inline float clamp1(float v) { return v > 1.f ? 1.f : (v < -1.f ? -1.f : v); }

}  // namespace soccer
