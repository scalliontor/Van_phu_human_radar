import socket
import threading
import time

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('10.255.255.255', 1))
        IP = s.getsockname()[0]
    except Exception:
        IP = '127.0.0.1'
    finally:
        s.close()
    return IP

class NetworkManager:
    def __init__(self, telemetry_callback=None):
        self.esp_ip = None
        self.telemetry_callback = telemetry_callback
        self.broadcast_port = 8888
        self.telemetry_port = 9000
        self.tcp_config_port = 9001
        
        self.running = True
        self.telemetry_thread = threading.Thread(target=self._telemetry_loop, daemon=True)
        self.telemetry_thread.start()

    def discover_esp(self):
        print("Step 1: Attempting Broadcast Discovery...")
        ip = self._try_discovery('<broadcast>')
        if ip: return ip
        
        local_ip = get_local_ip()
        if local_ip != '127.0.0.1':
            base_ip = local_ip.rsplit('.', 1)[0]
            print(f"Step 2: Broadcast failed. Sweeping {base_ip}.x (Unicast Sweep)...")
            return self._try_sweep(base_ip)
            
        return None

    def _try_discovery(self, target_ip):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            if target_ip == '<broadcast>':
                sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
            sock.settimeout(2.0)
            
            message = b"WHO_IS_RADAR_ESP32"
            sock.sendto(message, (target_ip, self.broadcast_port))
            
            while True:
                data, addr = sock.recvfrom(1024)
                if b"IAM_RADAR_ESP32" in data:
                    self.esp_ip = addr[0]
                    return self.esp_ip
        except socket.timeout:
            return None
        except Exception as e:
            print(f"Discovery error: {e}")
            return None

    def _try_sweep(self, base_ip):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            sock.settimeout(2.0)
            message = b"WHO_IS_RADAR_ESP32"
            
            # Fire 254 packets instantly (Unicast UDP has no connection overhead)
            for i in range(1, 255):
                target = f"{base_ip}.{i}"
                sock.sendto(message, (target, self.broadcast_port))
                
            # Wait for any successful reply
            while True:
                data, addr = sock.recvfrom(1024)
                if b"IAM_RADAR_ESP32" in data:
                    self.esp_ip = addr[0]
                    return self.esp_ip
        except socket.timeout:
            return None
        except Exception as e:
            print(f"Sweep error: {e}")
            return None

    def send_config(self, config_str):
        if not self.esp_ip:
            return False
            
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(2.0)
                s.connect((self.esp_ip, self.tcp_config_port))
                s.sendall((config_str + '\n').encode('utf-8'))
            return True
        except Exception as e:
            print(f"Config error: {e}")
            return False

    def _telemetry_loop(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.bind(('0.0.0.0', self.telemetry_port))
        
        while self.running:
            try:
                data, addr = sock.recvfrom(1024)
                # Ensure the data is from our discovered ESP (if we have one)
                if self.esp_ip and addr[0] != self.esp_ip:
                    continue
                    
                state = data.decode('utf-8').strip()
                if state in ['0', '1'] and self.telemetry_callback:
                    self.telemetry_callback(int(state))
            except Exception as e:
                time.sleep(0.1)

    def stop(self):
        self.running = False
