#include <Arduino.h>
#include "network_w5500.h"
#include "sensor_rd03.h"
#include "led_indicator.h"

// Target PC App Configuration
uint16_t targetPort = 9000;

// Pin Definitions
#define W5500_CS 5
#define RD03_PIN 4
#define RD03_RX 16
#define RD03_TX 17
#define LED_PIN 2

LedIndicator led(LED_PIN);
SensorRD03 radar(RD03_PIN, RD03_RX, RD03_TX);
NetworkW5500 network(W5500_CS);

unsigned long lastTelemetry = 0;

void setup() {
    Serial.begin(115200);
    led.begin();
    radar.begin();
    
    led.setSearching();
    network.begin(); 
    led.setConnected();
}

void loop() {
    network.maintain(); 
    led.update();

    String newConfig = network.checkTCPConfig();
    if (newConfig.length() > 0) {
        Serial.print("Forwarding Config to Radar: ");
        Serial.println(newConfig);
        radar.sendConfig(newConfig);
        // Briefly flash red/blue by reseting connection light logic (if you want visible feedback)
        led.setSearching(); 
    }

    bool hasPerson = radar.hasPerson();
    if (hasPerson) {
        led.setDetecting();
    } else {
        led.setConnected();
    }
    
    // Only send telemetry every 50ms to prevent flooding
    if (millis() - lastTelemetry > 50) {
        network.sendTelemetry(hasPerson, targetPort);
        lastTelemetry = millis();
    }
}
