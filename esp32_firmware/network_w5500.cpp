#include "network_w5500.h"

// Initialize with port 9001 for TCP Config Server
NetworkW5500::NetworkW5500(uint8_t csPin) : _csPin(csPin), _tcpServer(9001), _hasTarget(false) {}

void NetworkW5500::begin() {
    Ethernet.init(_csPin);
    
    Serial.println("Starting Ethernet connection...");
    // Retrieve IP via DHCP
    byte mac[] = { 0xDE, 0xAD, 0xBE, 0xEF, 0xFE, 0xED };
    if (Ethernet.begin(mac) == 0) {
        Serial.println("Failed to configure Ethernet using DHCP");
        // Handle failure... fallback to stationary IP if needed
    }
    
    Serial.print("ESP32 IP Address: ");
    Serial.println(Ethernet.localIP());

    _udp.begin(8888); // UDP Port for Discovery
    _tcpServer.begin(); // Start listening for PC App config
}

void NetworkW5500::maintain() {
    Ethernet.maintain(); // Keep DHCP lease alive
    handleDiscovery();
}

void NetworkW5500::handleDiscovery() {
    int packetSize = _udp.parsePacket();
    if (packetSize) {
        char packetBuffer[255];
        _udp.read(packetBuffer, 255);
        String msg = String(packetBuffer);
        if (msg.startsWith("WHO_IS_RADAR_ESP32")) {
            _targetIP = _udp.remoteIP(); // Save target IP automatically!
            _hasTarget = true;
            
            _udp.beginPacket(_udp.remoteIP(), _udp.remotePort());
            _udp.print("IAM_RADAR_ESP32");
            _udp.endPacket();
        }
    }
}

bool NetworkW5500::hasTargetIP() {
    return _hasTarget;
}

String NetworkW5500::checkTCPConfig() {
    String configCmd = "";
    EthernetClient client = _tcpServer.available();
    if (client) {
        if (client.available()) {
            configCmd = client.readStringUntil('\n');
            configCmd.trim();
        }
        client.stop();
    }
    return configCmd;
}

void NetworkW5500::sendTelemetry(bool hasPerson, uint16_t targetPort) {
    if (!_hasTarget) return; // Do not send if we don't know PC's IP yet
    _udp.beginPacket(_targetIP, targetPort);
    _udp.print(hasPerson ? "1" : "0");
    _udp.endPacket();
}
