#include <algorithm>

const byte soilSensorPin = 34;
const uint64_t sleepTime = 5 * 1000000; //5 seconds (will change later)
const int NUM_READINGS = 50;
const int PROCENT_OF_OUTLINERS = 10; 

int get_soil_humidity(){
  int pomiary[NUM_READINGS];

  for (int i = 0; i < NUM_READINGS; i++) {
    pomiary[i] = analogRead(soilSensorPin);
    //Serial.println(pomiary[i]);
    delay(50);
  }
  std::sort(pomiary, pomiary + NUM_READINGS);

  int outliners = NUM_READINGS * (PROCENT_OF_OUTLINERS/2) / 100;
  int sum = 0;

  for(int i=outliners; i<NUM_READINGS-outliners; i++){
    sum += pomiary[i];
  }

  return sum / (NUM_READINGS - 2*outliners);
}

void setup() {
  // Main code
  Serial.begin(115200);
  pinMode(soilSensorPin, INPUT);


  Serial.print("Sensor data: ");
  Serial.println(get_soil_humidity());
  Serial.print("Raw data: ");
  Serial.println(analogRead(soilSensorPin));

  //turning on deep sleep mode
  esp_sleep_enable_timer_wakeup(sleepTime);
  esp_deep_sleep_start();
}

void loop() {
  // Do not put code there
}
