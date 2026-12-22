// Nano 33 BLE Sense. Motor 1 = D11, Motor 2 = D12.
// DETACH releases both motors. DETACH,1 and DETACH,2 release one motor.
#include <Servo.h>

constexpr uint8_t PINS[] = {11, 12};
constexpr unsigned long FRAME_MS = 20;
constexpr int TICKS_PER_DEGREE = 5;

Servo servo[2];
int positionTicks[2] = {0, 0};
int active = -1;
int targetTicks;
unsigned long lastFrame;
char buffer[32];
size_t used = 0;
bool invalid = false;

void releaseAll() {
  active = -1;
  for (int i = 0; i < 2; ++i) {
    if (servo[i].attached()) servo[i].detach();
    pinMode(PINS[i], OUTPUT);
    digitalWrite(PINS[i], LOW);
  }
}

void writePosition(int i) {
  const long scale = 180L * TICKS_PER_DEGREE;
  servo[i].writeMicroseconds(
      500 + (positionTicks[i] * 2000L + scale / 2) / scale);
}

void reply(const char *prefix, int i, int angle, bool speed = false) {
  Serial.print(prefix);
  Serial.print(i + 1);
  Serial.print(',');
  Serial.print(angle);
  if (speed) Serial.print(",10");
  Serial.println();
}

void handleCommand(const char *line) {
  if (!strcmp(line, "DETACH1?")) {
    Serial.println("DETACH1 READY");
    return;
  }

  if (!strcmp(line, "DETACH,1")) {
    const int fingers = 0;
    if (active == fingers) active = -1;
    if (servo[fingers].attached()) servo[fingers].detach();
    pinMode(PINS[fingers], OUTPUT);
    digitalWrite(PINS[fingers], LOW);
    Serial.println("DONE,DETACH,1");
    return;
  }

  if (!strcmp(line, "DETACH2?")) {
    Serial.println("DETACH2 READY");
    return;
  }

  if (!strcmp(line, "DETACH,2")) {
    const int elbow = 1;
    if (active == elbow) active = -1;
    if (servo[elbow].attached()) servo[elbow].detach();
    pinMode(PINS[elbow], OUTPUT);
    digitalWrite(PINS[elbow], LOW);
    Serial.println("DONE,DETACH,2");
    return;
  }

  if (!strcmp(line, "DETACH")) {
    releaseAll();
    Serial.println("DONE,DETACH");
    return;
  }

  if (!strcmp(line, "STATUS")) {
    Serial.println(servo[0].attached() || servo[1].attached() ?
                   "GRIPPER_V2 ACTIVE" : "GRIPPER_V2 IDLE");
    return;
  }

  if (active >= 0) {
    Serial.println("ERR,busy");
    return;
  }

  const bool sync = !strncmp(line, "SYNC,", 5);
  const char *p = sync ? line + 5 : line;
  if ((p[0] != '1' && p[0] != '2') || p[1] != ',') {
    Serial.println("ERR,motor");
    return;
  }

  int i = p[0] - '1';
  p += 2;
  if (*p < '0' || *p > '9') {
    Serial.println("ERR,angle");
    return;
  }

  int angle = *p++ - '0';
  if (*p >= '0' && *p <= '9') angle = 10 * angle + (*p++ - '0');
  if (angle > 90) {
    Serial.println("ERR,angle");
    return;
  }

  if (sync) {
    if (*p) {
      Serial.println("ERR,format");
      return;
    }
    if (servo[i].attached()) {
      Serial.println("ERR,already_attached");
      return;
    }

    servo[i].attach(PINS[i], 500, 2500);
    if (!servo[i].attached()) {
      Serial.println("ERR,attach");
      return;
    }

    positionTicks[i] = angle * TICKS_PER_DEGREE;
    writePosition(i);
    reply("SYNCED,", i, angle);
    return;
  }

  if (strcmp(p, ",10")) {
    Serial.println("ERR,speed_or_format");
    return;
  }
  if (!servo[i].attached()) {
    Serial.println("ERR,reference_required");
    return;
  }

  targetTicks = angle * TICKS_PER_DEGREE;
  reply("ACK,", i, angle, true);
  if (positionTicks[i] == targetTicks) {
    reply("DONE,", i, angle);
    return;
  }

  active = i;
  lastFrame = millis();
}

void setup() {
  releaseAll();
  Serial.begin(9600);
}

void loop() {
  if (Serial.available()) {
    int c = Serial.read();
    if (c == '\n' || c == '\r') {
      buffer[used] = 0;
      if (invalid) Serial.println("ERR,format");
      else if (used) handleCommand(buffer);
      used = 0;
      invalid = false;
    } else if (c < 32 || c > 126 || used >= sizeof(buffer) - 1) {
      invalid = true;
    } else if (!invalid) {
      buffer[used++] = char(c);
    }
  }

  if (!Serial && (servo[0].attached() || servo[1].attached())) {
    releaseAll();
    return;
  }

  unsigned long now = millis();
  if (active < 0 || now - lastFrame < FRAME_MS) return;

  lastFrame = now;
  const int i = active;
  positionTicks[i] += positionTicks[i] < targetTicks ? 1 : -1;
  writePosition(i);

  if (positionTicks[i] == targetTicks) {
    active = -1;
    reply("DONE,", i, targetTicks / TICKS_PER_DEGREE);
  }
}