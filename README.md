# Van Phu Human Radar (Interactive TD System)

![Status](https://img.shields.io/badge/Status-Active-brightgreen)
![Arduino CLI](https://img.shields.io/badge/Arduino_CLI-ESP32-blue)
![Python](https://img.shields.io/badge/Python-GUI-yellow)
![TouchDesigner](https://img.shields.io/badge/TouchDesigner-OSC-gray)

A robust, ultra-low latency, and "Plug & Play" interactive art sensor pipeline. This project reads 24GHz FMCW radar data from an AI-Thinker RD-03 sensor via an ESP32, transmits it using a highly stable W5500 physical Ethernet module, and routes it to a Python PC Desktop App. 

The Python App acts as both a **Configuration GUI** for the radar hardware and an **OSC Bridge** forwarding the presence data directly to **TouchDesigner** via localhost.

---

## 🌟 Key Features

1. **Zero-Delay Ethernet Tracking**: Utilizes SPI-based W5500 instead of volatile WiFi for exhibition-grade network stability.
2. **3-Step Smart Discovery Protocol**: 
   - Uses a secure handshake (`WHO_IS_RADAR_ESP32`). 
   - Auto-discovers the ESP32 via Network Broadcast (`255.255.255.255`).
   - Fallbacks to blazing-fast Unicast IP Sweeping if the router blocks broadcasts.
   - Dynamic IP telemetry binding (No hardcoded PC IPs required!).
3. **Advanced GUI Dashboard**: The python app features a gorgeous Dark-Mode interface using `customtkinter`. It allows live tweaks to:
   - Minimum & Maximum limit distance (m)
   - Micro-motion sensitivity 
   - Hold Time delay (anti-flicker)
   - Environmental Auto-Calibration triggered by a single button.
4. **TouchDesigner Ready**: Instantly spits out `0` and `1` interactions to `127.0.0.1:10000` via generic OSC path `/radar/presence`.

---

## 📂 Architecture & Project Structure

```text
/
├── /esp32_firmware                 # Arduino Firmware targeting ESP32
│   ├── esp32_firmware.ino          # Main Arduino Sketch
│   ├── network_w5500.cpp/.h        # Handles 3-step TCP/UDP Handshake & Telemetry
│   ├── sensor_rd03.cpp/.h          # Handles hardware interrupts & Serial AT configs
│   └── led_indicator.cpp/.h        # State-based signaling sequences
│
├── /pc_config_app                  # Python Desktop Configuration App
│   ├── /src
│   │   ├── main.py                 # Core App lifecycle
│   │   ├── ui_layout.py            # CustomTkinter Radar parameter sliders
│   │   ├── network_manager.py      # UDP Broadcast, Uni-Sweep, Config sockets
│   │   └── osc_bridge.py           # TouchDesigner localhost router
│   ├── requirements.txt            
│   └── build_exe.bat               # Windows executable packager script
│
├── README.md                       
├── GUIDE.md                        # Vietnamese Architectural Specs
└── CONFIG.md                       # Sensor parameter instructions
```

---

## 🛠️ Hardware Wiring

| ESP32 Pin | Component Module | Role / Note |
| --- | --- | --- |
| `18` | W5500 SCK | SPI Clock |
| `19` | W5500 MISO | SPI MISO |
| `23` | W5500 MOSI | SPI MOSI |
| `5` | W5500 CS | SPI Chip Select |
| `4` | RD-03 IO | Hardware Interrupt (Presence 1/0) |
| `16` | RD-03 RX | Serial2 RX connection for configurations |
| `17` | RD-03 TX | Serial2 TX connection for configurations |
| `2` | Onboard LED | System Status Feedback (Searching, Idle, Detecting) |

---

## 🚀 Getting Started

### 1. Flashing the ESP32
The project uses standard Arduino `.ino` structure, allowing you to use `arduino-cli` directly from the terminal.

1. Install the required Ethernet library if you haven't already:
   ```bash
   arduino-cli lib install Ethernet
   ```
2. Compile the sketch for ESP32 (assuming `esp32:esp32:esp32` core is installed):
   ```bash
   arduino-cli compile --fqbn esp32:esp32:esp32 esp32_firmware
   ```
3. Upload to your board (replace `/dev/ttyUSB0` with your port):
   ```bash
   arduino-cli upload -p /dev/ttyUSB0 --fqbn esp32:esp32:esp32 esp32_firmware
   ```

### 2. Running the PC Dashboard
You can run this as a native Python script or compile it to a `.exe` for exhibition deployment.

**Running natively:**
```bash
cd pc_config_app
python3 -m venv venv
source venv/bin/activate       # On Linux/Mac OR venv\Scripts\activate on Windows
pip install -r requirements.txt
python3 src/main.py
```

**Packaging to Windows EXE:**
Simply run `build_exe.bat` on a Windows machine.

### 3. Pipeline Launch
1. Ensure the ESP32 W5500 is plugged into the same local network (Modem/Router) as your PC.
2. Open the PC App.
3. Click **Auto Discover**. The application will find the ESP32 automatically and bind the data pipeline.
4. Open **TouchDesigner**, drop an **OSC In CHOP**, set the port to `10000`, and you are ready to manipulate your patches!
