// Unit tests for the board-independent code. Run on a PC:  pio test -e native
#include <unity.h>
#include <math.h>
#include "soccer/Kinematics.h"
#include "soccer/Protocol.h"

using namespace soccer;

static void near(float a, float b) { TEST_ASSERT_FLOAT_WITHIN(1e-4f, b, a); }

void test_omni_forward() {
  // Forward: each wheel is projected on its counter-clockwise tangent -> FL, RL -0.707 and FR, RR +0.707.
  WheelCmd w = mixWheels(Drive::Omni4X, 1, 0, 0);
  near(w.w[0], -0.70710678f); near(w.w[1], 0.70710678f); near(w.w[2], -0.70710678f); near(w.w[3], 0.70710678f);
}
void test_omni_spin_is_equal() {
  WheelCmd w = mixWheels(Drive::Omni4X, 0, 0, 0.5f);
  for (float v : w.w) near(v, 0.5f);
}
void test_omni_saturates_keeping_direction() {
  WheelCmd w = mixWheels(Drive::Omni4X, 1, 1, 1);
  float peak = 0; for (float v : w.w) peak = fmaxf(peak, fabsf(v));
  near(peak, 1.0f);
}
void test_mecanum_strafe() {
  WheelCmd w = mixWheels(Drive::Mecanum4, 0, 1, 0);
  near(w.w[0], -1); near(w.w[1], 1); near(w.w[2], 1); near(w.w[3], -1);
}
void test_parse_drive() {
  Command c; TEST_ASSERT_TRUE(Parser::parseLine("V 0.5 -0.25 0.1", c));
  TEST_ASSERT_EQUAL((int)CmdType::Drive, (int)c.type); near(c.v[0], 0.5f); near(c.v[1], -0.25f); near(c.v[2], 0.1f);
}
void test_parse_errors() {
  Command c;
  Parser::parseLine("V 1 2", c); TEST_ASSERT_EQUAL((int)CmdType::Error, (int)c.type);
  Parser::parseLine("Y", c); TEST_ASSERT_EQUAL((int)CmdType::Error, (int)c.type);
  Parser::parseLine("D abc", c); TEST_ASSERT_EQUAL((int)CmdType::Error, (int)c.type);
}
void test_stream_and_legacy() {
  Parser p; Command c; int n = 0; CmdType seen[3];
  const char *s = "W$K 20\r\nzz$S\n";
  for (const char *q = s; *q; ++q) if (p.feed(*q, c)) seen[n++] = c.type;
  TEST_ASSERT_EQUAL(3, n);
  TEST_ASSERT_EQUAL((int)CmdType::Drive, (int)seen[0]);
  TEST_ASSERT_EQUAL((int)CmdType::Kick, (int)seen[1]);
  TEST_ASSERT_EQUAL((int)CmdType::Stop, (int)seen[2]);
}

int main(int, char **) {
  UNITY_BEGIN();
  RUN_TEST(test_omni_forward);
  RUN_TEST(test_omni_spin_is_equal);
  RUN_TEST(test_omni_saturates_keeping_direction);
  RUN_TEST(test_mecanum_strafe);
  RUN_TEST(test_parse_drive);
  RUN_TEST(test_parse_errors);
  RUN_TEST(test_stream_and_legacy);
  return UNITY_END();
}
