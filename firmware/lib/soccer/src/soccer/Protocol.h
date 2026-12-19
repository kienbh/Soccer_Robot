// Protocol.h - serial command parser shared by every board.
//
// Pure C++ (no Arduino dependency) so it can be unit-tested on a PC.
// Full specification: docs/protocol.md
//
//   Line commands start with '$' and end with '\n'  (115200 8N1 by default):
//     $V vx vy w     drive, normalised body velocity, each in [-1, 1]
//     $M a b c d     raw wheel duty FL FR RL RR, each in [-1, 1]
//     $D x           dribbler duty in [-1, 1]
//     $K ms          fire the kicker for `ms` milliseconds (clamped by the firmware)
//     $T i           test wheel i (0..3) at 30 % for one second
//     $S             stop everything
//     $?             status line
//     $P             ping -> "PONG"
//   Legacy single letters (2024 Raspberry Pi gamepad script) are still accepted:
//     W S A D Q E Z C  move,  G F  rotate,  M N  dribbler,  X  kick
#pragma once
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

namespace soccer {

enum class CmdType : uint8_t { None, Drive, Wheels, Dribbler, Kick, TestWheel, Stop, Status, Ping, Error };

struct Command {
  CmdType type = CmdType::None;
  float v[4] = {0, 0, 0, 0};  // numeric arguments
  bool legacy = false;        // came from a single-letter legacy command
  char letter = 0;            // the legacy letter, echoed back for the old Pi script
  const char *error = nullptr;
};

class Parser {
 public:
  // Feed one received byte. Returns true when `out` holds a complete command.
  bool feed(char c, Command &out) {
    if (inLine_) {
      if (c == '\r') return false;
      if (c == '\n') { inLine_ = false; buf_[len_] = 0; return parseLine(buf_, out); }
      if (len_ < sizeof(buf_) - 1) buf_[len_++] = c;
      else { inLine_ = false; out = Command{}; out.type = CmdType::Error; out.error = "line too long"; return true; }
      return false;
    }
    if (c == '$') { inLine_ = true; len_ = 0; return false; }
    return parseLegacy(c, out);
  }

  static bool parseLine(const char *line, Command &out) {
    out = Command{};
    while (*line == ' ') ++line;
    const char op = line[0];
    const char *p = line + 1;
    int n = 0;
    while (n < 4) {
      while (*p == ' ' || *p == ',') ++p;
      if (!*p) break;
      char *end = nullptr;
      float f = (float)strtod(p, &end);   // strtod: avr-libc has no strtof
      if (end == p) { out.type = CmdType::Error; out.error = "bad number"; return true; }
      out.v[n++] = f;
      p = end;
    }
    auto need = [&](int k) { if (n != k) { out.type = CmdType::Error; out.error = "wrong argument count"; return false; } return true; };
    switch (op) {
      case 'V': if (need(3)) out.type = CmdType::Drive; break;
      case 'M': if (need(4)) out.type = CmdType::Wheels; break;
      case 'D': if (need(1)) out.type = CmdType::Dribbler; break;
      case 'K': if (n == 0) { out.v[0] = 0; out.type = CmdType::Kick; } else if (need(1)) out.type = CmdType::Kick; break;
      case 'T': if (need(1)) out.type = CmdType::TestWheel; break;
      case 'S': out.type = CmdType::Stop; break;
      case '?': out.type = CmdType::Status; break;
      case 'P': out.type = CmdType::Ping; break;
      default: out.type = CmdType::Error; out.error = "unknown command";
    }
    return true;
  }

  // Legacy letters map to a fixed speed (fraction of full speed).
  static bool parseLegacy(char c, Command &out, float speed = 0.6f) {
    out = Command{};
    out.legacy = true;
    out.letter = c;
    const float s = speed, d = speed * 0.7071f;
    switch (c) {
      case 'W': set(out, CmdType::Drive, s, 0, 0); break;
      case 'S': set(out, CmdType::Drive, -s, 0, 0); break;
      case 'A': set(out, CmdType::Drive, 0, s, 0); break;
      case 'D': set(out, CmdType::Drive, 0, -s, 0); break;
      case 'Q': set(out, CmdType::Drive, d, d, 0); break;
      case 'E': set(out, CmdType::Drive, d, -d, 0); break;
      case 'Z': set(out, CmdType::Drive, -d, d, 0); break;
      case 'C': set(out, CmdType::Drive, -d, -d, 0); break;
      case 'G': set(out, CmdType::Drive, 0, 0, s); break;
      case 'F': set(out, CmdType::Drive, 0, 0, -s); break;
      case 'M': set(out, CmdType::Dribbler, 1, 0, 0); break;
      case 'N': set(out, CmdType::Dribbler, -1, 0, 0); break;
      case 'X': set(out, CmdType::Kick, 0, 0, 0); break;
      default: return false;  // ignore noise, spaces, newlines
    }
    return true;
  }

 private:
  static void set(Command &o, CmdType t, float a, float b, float c) { o.type = t; o.v[0] = a; o.v[1] = b; o.v[2] = c; }
  char buf_[64];
  uint8_t len_ = 0;
  bool inLine_ = false;
};

}  // namespace soccer
