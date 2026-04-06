#ifndef NETWORK_W5500_H
#define NETWORK_W5500_H

#include <Arduino.h>
#include <Ethernet.h>

class NetworkW5500 {
public:
    NetworkW5500(uint8_t csPin);
    void begin();
    void maintain();
    void sendTelemetry(bool hasPerson, uint16_t targetPort);
    bool hasTargetIP();
    String checkTCPConfig();
    
private:
    uint8_t _csPin;
    EthernetUDP _udp;
    EthernetServer _tcpServer;
    IPAddress _targetIP;
    bool _hasTarget;
    void handleDiscovery();
};

#endif
