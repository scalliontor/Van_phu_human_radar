#ifndef LED_INDICATOR_H
#define LED_INDICATOR_H

#include <Arduino.h>

class LedIndicator {
public:
    LedIndicator(uint8_t pin);
    void begin();
    void update();
    
    void setSearching();
    void setConnected();
    void setDetecting();

private:
    uint8_t _pin;
    unsigned long _lastToggle;
    int _interval;
    bool _state;
    enum State { SEARCHING, CONNECTED, DETECTING } _currentState;
};

#endif
