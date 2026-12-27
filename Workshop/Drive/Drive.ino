// Adafruit ESP32 Feather V2, Arduino-ESP32 3.x. One run per reset.
// Read Guide.pdf before wiring. Upload and reset only with VM isolated.
#include "Control.h"
using namespace bench;
constexpr bool ENABLE_BENCH = false; // First upload MUST stay disabled.
constexpr Settings PLAN = {PULSE, 20, 80, 0.0f, 0.0f};
constexpr int SIGN = 1; // +/-1 after a pulse and independent direction check
constexpr int A = 27, B = 33, PWM = 26, SLEEP_PIN = 32;
constexpr int HOLD = 19, START = 14, FAULT_PIN = 21;
portMUX_TYPE mux = portMUX_INITIALIZER_UNLOCKED;
volatile int count = 0, previousAB = 0;
volatile bool illegal = false;
struct Sample { uint32_t us; int ticks, duty; State state; };
Sample rows[55];
int used = 0;
bool attached = false;
Control ctrl(PLAN);

int readAB() { return 2 * digitalRead(A) + digitalRead(B); }
void onEdge() {
  portENTER_CRITICAL_ISR(&mux);
  int ab = readAB();
  int d = delta(previousAB, ab);
  if (d == 2) illegal = true;
  else count += SIGN * d;
  previousAB = ab;
  portEXIT_CRITICAL_ISR(&mux);
}
void off() {
  digitalWrite(SLEEP_PIN, LOW);
  if (attached) ledcWrite(PWM, 0);
}
void park() {
  off();
  for (;;) delay(100);
}
bool down(int pin) { return digitalRead(pin) == LOW; }
void setup() {
  pinMode(SLEEP_PIN, OUTPUT);
  off();
  pinMode(PWM, OUTPUT);
  digitalWrite(PWM, LOW);
  Serial.begin(115200);
  pinMode(A, INPUT); pinMode(B, INPUT);
  pinMode(HOLD, INPUT_PULLUP); pinMode(START, INPUT_PULLUP);
  pinMode(FAULT_PIN, INPUT);
  delay(600);
  if (!ENABLE_BENCH || ctrl.state != RUN || (SIGN != 1 && SIGN != -1)) {
    Serial.println("DISABLED"); park();
  }
  attached = ledcAttach(PWM, 16000, 8);
  if (!attached || !ledcWrite(PWM, 0)) park();
  if (down(HOLD) || down(START)) park();
  Serial.println("READY. Check VM. Hold first, then tap START within 30 s.");
  uint32_t ready = millis();
  while (!down(HOLD)) {
    if (down(START) || millis()-ready > 30000) park();
    delay(1);
  }
  delay(35);
  if (!down(HOLD) || down(START)) park();
  while (!down(START)) {
    if (!down(HOLD) || millis()-ready > 30000) park();
    delay(1);
  }
  delay(25);
  if (!down(START) || !down(HOLD) || down(FAULT_PIN)) park();
  previousAB = readAB();
  attachInterrupt(digitalPinToInterrupt(A), onEdge, CHANGE);
  attachInterrupt(digitalPinToInterrupt(B), onEdge, CHANGE);
  digitalWrite(SLEEP_PIN, HIGH);
  delay(5);
  if (!down(HOLD) || down(FAULT_PIN) || illegal || count != 0) park();
  const uint32_t start = micros();
  if (!ledcWrite(PWM, ctrl.duty)) park();
  rows[used++] = {0, 0, ctrl.duty, RUN};
  int lastCount = 0;
  while (ctrl.state == RUN) {
    bool held = down(HOLD), fault = down(FAULT_PIN);
    if (held && !fault && !illegal && micros()-start-ctrl.last < PERIOD) {
      delay(1); continue;
    }
    portENTER_CRITICAL(&mux);
    uint32_t now = micros()-start;
    int t = count;
    bool bad = illegal;
    portEXIT_CRITICAL(&mux);
    ctrl.tick(now, t-lastCount, held, fault, bad);
    lastCount = t;
    if (ctrl.state == RUN && !ledcWrite(PWM, ctrl.duty)) ctrl.stop(WRITE_FAIL);
    if (ctrl.state != RUN) off();
    rows[used++] = {now, t, ctrl.duty, ctrl.state};
  }
  off();
  detachInterrupt(digitalPinToInterrupt(A)); detachInterrupt(digitalPinToInterrupt(B));
  Serial.println("us,ticks,pwm,target,state");
  for (int i=0; i<used; ++i) {
    Sample r = rows[i];
    Serial.printf("%lu,%d,%d,%d,%s\n", (unsigned long)r.us, r.ticks, r.duty,
                  PLAN.rpm, label(r.state));
  }
  park();
}
void loop() { off(); }
