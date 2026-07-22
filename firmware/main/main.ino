#include <algorithm>
#include <DHT.h>

const byte soilSensorPin = 34;
const byte dhtPin = 14;

const uint64_t sleepTime = 10 * 1000000;  // 10 seconds (will change later)
const int NUM_READINGS = 50;
const int PERCENT_OF_OUTLIERS = 10;

const float ERROR_HUMIDITY = -1.0;
const float ERROR_TEMPERATURE = -273.15;

#define DHTTYPE DHT11
DHT dht(dhtPin, DHTTYPE);

int get_soil_moisture() {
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

float get_air_humidity(){
  //getting humidity from sensor
  float air_humidity = dht.readHumidity();
  if(isnan(air_humidity))
    return ERROR_HUMIDITY;
  return air_humidity;
}

float get_air_temperature(){
  //getting temperature from sensor
  float air_temperature = dht.readTemperature();
  if(isnan(air_temperature))
    return ERROR_TEMPERATURE;
  return air_temperature;
}


void setup() {
  // setup
  Serial.begin(115200);
  pinMode(soilSensorPin, INPUT);
  dht.begin();

  delay(2000); // Wait 2s for DHT11 sensor to warm up and stabilize after boot

  // read sensors
  float air_temperature = get_air_temperature();
  float air_humidity = get_air_humidity();

  Serial.print("Soil moisture: ");
  Serial.println(get_soil_moisture());
  if(air_temperature == ERROR_TEMPERATURE || air_humidity == ERROR_HUMIDITY){
    Serial.print("Sensor has encounter an error. ");
  } else {
    Serial.print("Temperature: ");
    Serial.println(air_temperature);
    Serial.print("Humidity: ");
    Serial.println(air_humidity);
  }

  // deep sleep
  esp_sleep_enable_timer_wakeup(sleepTime);
  esp_deep_sleep_start();
}


void loop() {}
