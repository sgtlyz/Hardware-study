// Host regression and a toy first-order plant. Never connects to a device.
#include "Drive/Control.h"
#include <cassert>
#include <cmath>
#include <iostream>
#include <string>
using namespace bench;
const Settings plan = {TRACK, 35, 90, 1.0f, 4.0f};
void checkStops() {
  int cycle[] = {0,1,3,2,0};
  for (int i=0;i<4;i++) {
    assert(delta(cycle[i], cycle[i+1]) == 1);
    assert(delta(cycle[i+1], cycle[i]) == -1);
    assert(delta(i, i) == 0 && delta(i, i ^ 3) == 2);
  }
  for (State expected : {RELEASE, FAULT, EDGE, LATE, REVERSE, FAST, STILL}) {
    Control c(plan);
    int steps = expected == STILL ? 0 : expected == REVERSE ? -1 : expected == FAST ? 70 : 24;
    for (unsigned j=1; j<=3; j++)
      c.tick(j * (expected == LATE ? 45001 : PERIOD), steps,
             expected != RELEASE, expected == FAULT, expected == EDGE);
    c.tick(160000, 20, true, false, false);
    assert(c.state == expected && !c.duty && !c.integral);
  }
  Control bad({TRACK, 99, 80, 0, 0});
  assert(bad.state == CONFIG && !bad.duty);
  Control pulse({PULSE, 20, 80, 0, 0});
  for (unsigned i=1; i<=4; i++) pulse.tick(i*PERIOD, 15, true, false, false);
  assert(pulse.state == DONE && pulse.last == 160000 && !pulse.duty);
  Control high({TRACK, 35, 140, 1, 8});
  high.tick(PERIOD, 1, true, false, false);
  assert(high.duty == LIMIT && !high.integral);
  Control low({TRACK, 20, 5, 2, 8});
  low.tick(PERIOD, 60, true, false, false);
  assert(!low.duty && !low.integral);
}

int main(int argc, char** argv) {
  checkStops();
  Settings trial = plan;
  if (argc > 1) {
    const std::string target(argv[1]);
    if (argc != 2 || (target != "20" && target != "35")) {
      std::cerr << "Usage: replay [20|35]\n";
      return 2;
    }
    trial.rpm = target == "20" ? 20 : 35;
  }
  Control c(trial);
  double v=0, x=0;
  int t=0;
  std::cout << "us,ticks,pwm,target,state\n0,0," << c.duty << "," << trial.rpm << ",RUN\n";
  for (unsigned i=1; i<=50; i++) {
    // Synthetic loss of plant gain after 0.8 s.
    v += 0.30*((i<=20 ? 0.39 : 0.32)*c.duty-v);
    x += v*0.04*CPR/60;
    int next=int(std::round(x));
    c.tick(i*PERIOD, next-t, true, false, false);
    t=next;
    assert(c.duty >= 0 && c.duty <= LIMIT);
    std::cout << i*PERIOD << "," << t << "," << c.duty << "," << trial.rpm << "," << label(c.state) << "\n";
  }
  assert(c.state==DONE && !c.duty);
}
