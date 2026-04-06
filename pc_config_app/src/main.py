from ui_layout import AppUI
from network_manager import NetworkManager
from osc_bridge import OSCBridge

def main():
    osc = OSCBridge()
    net = NetworkManager()
    
    app = AppUI(net, osc)
    
    # Catch window close
    def on_closing():
        net.stop()
        app.destroy()
        
    app.protocol("WM_DELETE_WINDOW", on_closing)
    app.mainloop()

if __name__ == "__main__":
    main()
