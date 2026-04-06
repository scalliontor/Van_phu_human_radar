#ifndef SENSOR_RD03_H
#define SENSOR_RD03_H

#include <Arduino.h>

class SensorRD03 {
public:
    SensorRD03(uint8_t interruptPin, uint8_t rxPin, uint8_t txPin);
    void begin();
    bool hasPerson();
    void sendConfig(const String& configCmd);
    
private:
    uint8_t _interruptPin;
    uint8_t _rxPin;
    uint8_t _txPin;
};

#endif
