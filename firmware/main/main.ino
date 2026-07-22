#include <algorithm>

const byte soilSensorPin = 34;
const uint64_t sleepTime = 5 * 1000000;  // 5 seconds (will change later)
const int NUM_READINGS = 50;
const int PERCENT_OF_OUTLIERS = 10; 


int get_soil_humidity() {
  // setup
  int measurements[NUM_READINGS];
  int outliers = NUM_READINGS * (PERCENT_OF_OUTLIERS/2) / 100;
  int sum = 0;

  // gather measurements
  for (int i = 0; i < NUM_READINGS; i++) {
    measurements[i] = analogRead(soilSensorPin);
    delay(50);
  }

  // count only outliers
  std::sort(measurements, measurements + NUM_READINGS);
  for (int i = outliers; i < NUM_READINGS - outliers; i++) {
    sum += measurements[i];
  }

  // return average
  return sum / (NUM_READINGS - 2 * outliers);
}


void setup() {
  // setup
  Serial.begin(115200);
  pinMode(soilSensorPin, INPUT);

  // read sensors
  Serial.print("Sensor data: ");
  Serial.println(get_soil_humidity());
  Serial.print("Raw data: ");
  Serial.println(analogRead(soilSensorPin));

  // deep sleep
  esp_sleep_enable_timer_wakeup(sleepTime);
  esp_deep_sleep_start();
}


void loop() {}
