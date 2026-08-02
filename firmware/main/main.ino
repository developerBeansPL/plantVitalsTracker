#include <algorithm>
#include <DHT.h>
#include <WiFi.h>
#include <HTTPClient.h>

// wifi information
const char* ssid = "";
const char* password = "";
const char* serverUrl = "";
const char* apiKey = "";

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

bool is_battery_low() {
  return false; 
}


void setup() {
  // setup
  Serial.begin(115200);
  pinMode(soilSensorPin, INPUT);
  dht.begin();

  WiFi.begin(ssid, password);
  Serial.print("Connecting to WiFi...");

  unsigned long startWait = millis();
  while (WiFi.status() != WL_CONNECTED && millis() - startWait < 5000) {
    delay(500);
    Serial.print(".");
  }
  Serial.println();

  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("WiFi connected!");
  } else {
    Serial.println("WiFi failed! Sleeping...");
    esp_sleep_enable_timer_wakeup(sleepTime);
    esp_deep_sleep_start();
  }

  // read sensors
  float air_temperature = get_air_temperature();
  float air_humidity = get_air_humidity();
  int soil_moisture = get_soil_moisture();
  bool battery_low = is_battery_low();

  Serial.print("Soil moisture: ");
  Serial.println(soil_moisture);
  if(air_temperature == ERROR_TEMPERATURE || air_humidity == ERROR_HUMIDITY){
    Serial.print("Sensor has encounter an error. ");
  } else {
    Serial.print("Temperature: ");
    Serial.println(air_temperature);
    Serial.print("Humidity: ");
    Serial.println(air_humidity);
  }

  // Packing data for sending
  uint32_t version_raw = 0;
  uint32_t soil_raw = (soil_moisture >= 4000) ? 4094 : soil_moisture;
  
  uint32_t hum_raw = 127; 
  if (air_humidity != ERROR_HUMIDITY) {
    hum_raw = constrain(round(air_humidity), 0, 100);
  }

  uint32_t temp_raw = 0;
  if (air_temperature != ERROR_TEMPERATURE) {
    temp_raw = constrain(round(air_temperature) + 63, 1, 126); 
  }

  uint32_t batt_raw = battery_low ? 1 : 0;

  uint32_t payload32 = 0;
  payload32 |= (version_raw & 0x1F) << 27;
  payload32 |= (soil_raw & 0xFFF) << 15;
  payload32 |= (hum_raw & 0x7F) << 8;
  payload32 |= (temp_raw & 0x7F) << 1;
  payload32 |= (batt_raw & 0x01);

  uint8_t buffer[4];
  buffer[0] = (payload32 >> 24) & 0xFF;
  buffer[1] = (payload32 >> 16) & 0xFF;
  buffer[2] = (payload32 >> 8) & 0xFF;
  buffer[3] = payload32 & 0xFF;

  HTTPClient http;
  http.begin(serverUrl);
  http.addHeader("X-API-Key", apiKey);
  http.addHeader("Content-Type", "application/octet-stream");
  Serial.println("Wysylanie danych na serwer...");

  int httpResponseCode = http.POST(buffer, 4);

  if (httpResponseCode > 0) {
    Serial.printf("HTTP Response code: %d\n", httpResponseCode);
  } else {
    Serial.printf("Error code: %s\n", http.errorToString(httpResponseCode).c_str());
  }
  
  http.end();

  // deep sleep
  WiFi.disconnect(true);
  WiFi.mode(WIFI_OFF);
  esp_sleep_enable_timer_wakeup(sleepTime);
  esp_deep_sleep_start();
}


void loop() {}
