#include "sensor_rd03.h"

SensorRD03::SensorRD03(uint8_t interruptPin, uint8_t rxPin, uint8_t txPin) 
    : _interruptPin(interruptPin), _rxPin(rxPin), _txPin(txPin) {}

void SensorRD03::begin() {
    pinMode(_interruptPin, INPUT);
    // Initialize Serial2 for configuration
    Serial2.begin(115200, SERIAL_8N1, _rxPin, _txPin);
}

bool SensorRD03::hasPerson() {
    // Read GPIO directly. Alternatively, use attachInterrupt for extremely low latency.
    return digitalRead(_interruptPin) == HIGH;
}

void SensorRD03::sendConfig(const String& configCmd) {
    // Forward the AT/Hex config command to RD-03
    Serial2.print(configCmd);
}
