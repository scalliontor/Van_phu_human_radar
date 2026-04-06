from pythonosc import udp_client

class OSCBridge:
    def __init__(self, ip='127.0.0.1', port=10000):
        self.ip = ip
        self.port = port
        self.client = udp_client.SimpleUDPClient(self.ip, self.port)
        
    def send_radar_state(self, state):
        # state is 0 or 1
        self.client.send_message("/radar/presence", int(state))
        
    def update_target(self, ip, port):
        self.ip = ip
        self.port = port
        self.client = udp_client.SimpleUDPClient(self.ip, self.port)
