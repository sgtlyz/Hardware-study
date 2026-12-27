// Board: Adafruit ESP32 Feather V2. No motor board connected.
// Send a lower-case c from a local terminal to capture one stationary pose.
#include <Adafruit_LSM6DSOX.h>
#include <Wire.h>

Adafruit_LSM6DSOX imu;
void setup() {
  Serial.begin(115200);
  Wire.begin();
  if (!imu.begin_I2C()) {
    Serial.println("NO IMU - inspect power, cable and board selection");
    for (;;) delay(1000);
  }
  Serial.println("Stationary capture ready. Send c for 50 samples.");
}

void loop() {
  if (Serial.read() != 'c') { delay(10); return; }
  sensors_event_t a, g, temp;
  Serial.println("us,ax,ay,az,gy");
  uint32_t start = micros();
  for (int i = 0; i < 50; ++i) {
    if (!imu.getEvent(&a, &g, &temp)) { Serial.println("READ ERROR"); return; }
    Serial.printf("%lu,%.5f,%.5f,%.5f,%.5f\n", (unsigned long)(micros()-start),
                  a.acceleration.x, a.acceleration.y, a.acceleration.z, g.gyro.y);
    delay(20);  // Record the actual interval. This is not a sampling clock.
  }
}
