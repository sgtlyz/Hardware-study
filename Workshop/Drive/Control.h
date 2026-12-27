#pragma once
#include <stdint.h>

// All speeds are output-shaft rpm. All commands are 8-bit counts.
namespace bench {
constexpr float CPR = 12.0f * 100.37f;
constexpr unsigned PERIOD = 40000;  // us
constexpr int LIMIT = 140;
enum Mode { PULSE, FIXED, TRACK };
enum State { RUN, DONE, RELEASE, FAULT, LATE, EDGE, REVERSE, FAST, STILL, CONFIG, WRITE_FAIL };
inline const char* label(State s) {
  const char* names[] = {"RUN","DONE","RELEASE","FAULT","LATE","EDGE",
                         "REVERSE","FAST","STILL","CONFIG","WRITE_FAIL"};
  return names[s];
}
inline int delta(int oldAB, int ab) {
  // Forward convention 00,01,11,10,00. Two changed bits = lost transition.
  const int8_t lookup[] = {0,1,-1,2, -1,0,2,1, 1,2,0,-1, 2,-1,1,0};
  return lookup[oldAB * 4 + ab];
}
struct Settings {
  Mode mode;
  int rpm, bias;
  float kp, ki;  // PWM/rpm, PWM/(rpm s)
};
struct Control {
  Settings p;
  State state = RUN;
  int duty = 0;
  float integral = 0;
  uint32_t last = 0, quiet = 0;
  explicit Control(Settings config) : p(config) {
    if ((p.mode != PULSE && p.mode != FIXED && p.mode != TRACK) ||
        (p.rpm != 20 && p.rpm != 35) || p.bias < 1 || p.bias > LIMIT ||
        !(p.kp >= 0 && p.kp <= 2 && p.ki >= 0 && p.ki <= 8)) stop(CONFIG);
    else duty = p.bias;
  }
  void stop(State s) {
    if (state == RUN) state = s;
    duty = 0;
    integral = 0;
  }
  void tick(uint32_t now, int steps, bool held, bool fault, bool badEdge) {
    if (state != RUN) return;
    if (!held) return stop(RELEASE);
    if (fault) return stop(FAULT);
    if (badEdge) return stop(EDGE);
    const uint32_t dt = now - last;
    if (dt < PERIOD || dt > PERIOD + 5000) return stop(LATE);
    last = now;
    if (steps < 0) return stop(REVERSE);
    const float seconds = dt * 1e-6f;
    const float speed = 60 * float(steps) / (CPR * seconds);
    if (speed > 80) return stop(FAST);
    quiet = steps ? 0 : quiet + dt;
    if (quiet >= 120000) return stop(STILL);
    if (now >= (p.mode == PULSE ? 160000u : 2000000u)) return stop(DONE);
    if (p.mode != TRACK) return;
    const float e = p.rpm - speed;
    const float trial = integral + p.ki * e * seconds;
    const float candidate = p.bias + p.kp * e + trial;
    if (!((candidate > LIMIT && e > 0) || (candidate < 0 && e < 0)))
      integral = trial;
    float u = p.bias + p.kp * e + integral;
    duty = u < 0 ? 0 : (u > LIMIT ? LIMIT : int(u + 0.5f));
  }
};
}
