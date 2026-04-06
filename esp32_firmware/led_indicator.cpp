#include "led_indicator.h"

LedIndicator::LedIndicator(uint8_t pin) : _pin(pin), _state(false), _currentState(SEARCHING), _interval(500), _lastToggle(0) {}

void LedIndicator::begin() {
    pinMode(_pin, OUTPUT);
    digitalWrite(_pin, LOW);
}

void LedIndicator::setSearching() {
    _currentState = SEARCHING;
    _interval = 500; // Blink fast when searching
}

void LedIndicator::setConnected() {
    _currentState = CONNECTED;
    digitalWrite(_pin, HIGH); // Solid ON when connected and idle
}

void LedIndicator::setDetecting() {
    _currentState = DETECTING;
    _interval = 100; // Blink very fast when detecting person
}

void LedIndicator::update() {
    if (_currentState == CONNECTED) return;

    if (millis() - _lastToggle >= _interval) {
        _lastToggle = millis();
        _state = !_state;
        digitalWrite(_pin, _state ? HIGH : LOW);
    }
}
