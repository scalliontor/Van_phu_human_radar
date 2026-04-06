import customtkinter as ctk

class AppUI(ctk.CTk):
    def __init__(self, network_manager, osc_bridge):
        super().__init__()
        
        self.network_manager = network_manager
        self.osc_bridge = osc_bridge
        
        self.title("Interactive Radar TD System Config")
        self.geometry("400x600")
        
        # Discovery Section
        self.frame_discover = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_discover.pack(pady=5, padx=20, fill="x")

        self.lbl_status = ctk.CTkLabel(self.frame_discover, text="Status: Disconnected", text_color="red")
        self.lbl_status.pack(pady=5)

        self.btn_discover = ctk.CTkButton(self.frame_discover, text="Auto Discover (Broadcast + Sweep)", command=self.run_discovery)
        self.btn_discover.pack(pady=5, fill="x")

        self.frame_manual = ctk.CTkFrame(self.frame_discover, fg_color="transparent")
        self.frame_manual.pack(pady=5, fill="x")
        
        self.entry_ip = ctk.CTkEntry(self.frame_manual, placeholder_text="Or enter IP manually (e.g. 192.168.1.50)")
        self.entry_ip.pack(side="left", padx=(0, 5), expand=True, fill="x")
        
        self.btn_connect = ctk.CTkButton(self.frame_manual, text="Connect", command=self.manual_connect, width=80)
        self.btn_connect.pack(side="right")
        
        # Sensor Info
        self.lbl_sensor = ctk.CTkLabel(self, text="Radar State: 0", font=("Arial", 24))
        self.lbl_sensor.pack(pady=20)
        
        # Configuration Section
        self.frame_config = ctk.CTkFrame(self)
        self.frame_config.pack(pady=10, padx=20, fill="x")
        
        # Min Distance
        self.lbl_min_dist = ctk.CTkLabel(self.frame_config, text="Min Distance: 0.2m")
        self.lbl_min_dist.pack(pady=(10, 0))
        self.slider_min_dist = ctk.CTkSlider(self.frame_config, from_=0.0, to=1.0, command=lambda v: self.lbl_min_dist.configure(text=f"Min Distance: {v:.1f}m"))
        self.slider_min_dist.set(0.2)
        self.slider_min_dist.pack(pady=0, padx=10, fill="x")
        
        # Max Distance
        self.lbl_max_dist = ctk.CTkLabel(self.frame_config, text="Max Distance: 6.0m")
        self.lbl_max_dist.pack(pady=(10, 0))
        self.slider_max_dist = ctk.CTkSlider(self.frame_config, from_=1.0, to=6.0, command=lambda v: self.lbl_max_dist.configure(text=f"Max Distance: {v:.1f}m"))
        self.slider_max_dist.set(6.0)
        self.slider_max_dist.pack(pady=0, padx=10, fill="x")
        
        # Sensitivity
        self.lbl_sens = ctk.CTkLabel(self.frame_config, text="Sensitivity: 50")
        self.lbl_sens.pack(pady=(10, 0))
        self.slider_sens = ctk.CTkSlider(self.frame_config, from_=0, to=100, command=lambda v: self.lbl_sens.configure(text=f"Sensitivity: {int(v)}"))
        self.slider_sens.set(50)
        self.slider_sens.pack(pady=0, padx=10, fill="x")
        
        # Hold Time Delay
        self.lbl_hold = ctk.CTkLabel(self.frame_config, text="Hold Time Delay: 5s")
        self.lbl_hold.pack(pady=(10, 0))
        self.slider_hold = ctk.CTkSlider(self.frame_config, from_=0, to=60, command=lambda v: self.lbl_hold.configure(text=f"Hold Time Delay: {int(v)}s"))
        self.slider_hold.set(5)
        self.slider_hold.pack(pady=0, padx=10, fill="x")
        
        # Actions
        self.frame_actions = ctk.CTkFrame(self.frame_config, fg_color="transparent")
        self.frame_actions.pack(pady=15, fill="x")
        
        self.btn_apply = ctk.CTkButton(self.frame_actions, text="Apply Configs", command=self.apply_configs)
        self.btn_apply.pack(side="left", padx=10, expand=True)

        self.btn_calibrate = ctk.CTkButton(self.frame_actions, text="Auto Calibrate", command=self.auto_calibrate, fg_color="#D35B5B", hover_color="#C24949")
        self.btn_calibrate.pack(side="right", padx=10, expand=True)
        
        # Wire callbacks
        self.network_manager.telemetry_callback = self.on_telemetry

    def run_discovery(self):
        self.lbl_status.configure(text="Status: Searching...", text_color="orange")
        self.update()
        
        ip = self.network_manager.discover_esp()
        if ip:
            self.lbl_status.configure(text=f"Status: Connected to {ip}", text_color="green")
        else:
            self.lbl_status.configure(text="Status: Discovery Failed", text_color="red")

    def manual_connect(self):
        ip = self.entry_ip.get().strip()
        if ip:
            self.lbl_status.configure(text="Status: Connecting...", text_color="orange")
            self.update()
            # Try to ping the manual IP to force ESP32 to save our PC's IP for telemetry
            found_ip = self.network_manager._try_discovery(ip)
            if found_ip:
                self.lbl_status.configure(text=f"Status: Connected to {found_ip}", text_color="green")
            else:
                self.lbl_status.configure(text="Status: Connection Failed (No Reply)", text_color="red")

    def apply_configs(self):
        min_d = self.slider_min_dist.get()
        max_d = self.slider_max_dist.get()
        sens = int(self.slider_sens.get())
        hold = int(self.slider_hold.get())
        
        cmd = f"CFG:MIN={min_d:.1f},MAX={max_d:.1f},SENS={sens},HOLD={hold}"
        success = self.network_manager.send_config(cmd)
        if success:
            print(f"Applied configs: {cmd}")
        else:
            print("Failed to apply configs")

    def auto_calibrate(self):
        cmd = "CFG:CALIBRATE"
        success = self.network_manager.send_config(cmd)
        if success:
            print("Sent auto calibrate command")
        else:
            print("Failed to send auto calibrate command")

    def on_telemetry(self, state):
        self.lbl_sensor.configure(text=f"Radar State: {state}")
        self.osc_bridge.send_radar_state(state)
