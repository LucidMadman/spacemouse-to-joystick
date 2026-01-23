"""
SpaceMouse to vJoy Virtual Joystick Driver
Reads 3DConnexion SpaceMouse input and maps it to a vJoy virtual joystick device
Compatible with Windows 11

Requirements:
    pip install pywinusb pyvjoy

Make sure vJoy is installed and configured with at least:
    - 6 axes (X, Y, Z, Rx, Ry, Rz)
    - 2+ buttons
"""

import pyvjoy
import time
import sys
from pywinusb import hid

# vJoy device ID (usually 1, check vJoy Configure tool)
VJOY_DEVICE_ID = 1

# 3DConnexion SpaceMouse Vendor and Product IDs
SPACEMOUSE_VENDOR_ID = 0x046d  # 3DConnexion/Logitech
# Common SpaceMouse Product IDs:
SPACEMOUSE_PRODUCT_IDS = [
    0xc62e,  # SpaceMouse Wireless
    0xc62f,  # SpaceMouse Wireless (receiver)
    0xc626,  # SpaceMouse Pro Wireless
    0xc628,  # SpaceMouse Pro
    0xc627,  # SpaceMouse Compact
    0xc629,  # SpaceMouse Wireless Kit
]

class SpaceMouseToVJoy:
    def __init__(self):
        self.vjoy = None
        self.device = None
        self.running = False
        
        # Center position for axes (vJoy uses 0-32768 range, center is 16384)
        self.center = 16384
        self.max_value = 32768
        
        # Store current axis values
        self.tx = 0  # Translation X
        self.ty = 0  # Translation Y
        self.tz = 0  # Translation Z
        self.rx = 0  # Rotation X (pitch)
        self.ry = 0  # Rotation Y (yaw)
        self.rz = 0  # Rotation Z (roll)
        
    def init_vjoy(self):
        """Initialize vJoy device"""
        try:
            self.vjoy = pyvjoy.VJoyDevice(VJOY_DEVICE_ID)
            print(f"✓ vJoy Device {VJOY_DEVICE_ID} initialized successfully")
            
            # Reset all axes to center
            self.reset_axes()
            return True
        except Exception as e:
            print(f"✗ Failed to initialize vJoy: {e}")
            print("  Make sure vJoy is installed and device is configured")
            return False
    
    def reset_axes(self):
        """Reset all axes to center position"""
        self.vjoy.set_axis(pyvjoy.HID_USAGE_X, self.center)
        self.vjoy.set_axis(pyvjoy.HID_USAGE_Y, self.center)
        self.vjoy.set_axis(pyvjoy.HID_USAGE_Z, self.center)
        self.vjoy.set_axis(pyvjoy.HID_USAGE_RX, self.center)
        self.vjoy.set_axis(pyvjoy.HID_USAGE_RY, self.center)
        self.vjoy.set_axis(pyvjoy.HID_USAGE_RZ, self.center)
        print("✓ All axes reset to center")
    
    def find_spacemouse(self):
        """Find and connect to SpaceMouse device"""
        print("Searching for SpaceMouse device...")
        
        all_devices = hid.HidDeviceFilter(vendor_id=SPACEMOUSE_VENDOR_ID).get_devices()
        
        for device in all_devices:
            if device.product_id in SPACEMOUSE_PRODUCT_IDS:
                self.device = device
                print(f"✓ Found: {device.product_name}")
                print(f"  Vendor ID: 0x{device.vendor_id:04x}")
                print(f"  Product ID: 0x{device.product_id:04x}")
                return True
        
        print("✗ SpaceMouse not found!")
        print("  Make sure your SpaceMouse is connected")
        print("  Supported models: SpaceMouse Wireless, Pro, Compact")
        return False
    
    def normalize_value(self, value, max_input=350):
        """
        Normalize SpaceMouse input value to vJoy range
        SpaceMouse typically outputs values around -350 to +350
        vJoy expects 0 to 32768 (center at 16384)
        """
        # Clamp input value
        value = max(-max_input, min(max_input, value))
        
        # Normalize to -1.0 to 1.0
        normalized = value / max_input
        
        # Scale to vJoy range
        vjoy_value = int(self.center + (normalized * self.center))
        
        # Ensure within bounds
        return max(0, min(self.max_value - 1, vjoy_value))
    
    def parse_spacemouse_data(self, data):
        """Parse raw HID data from SpaceMouse"""
        # SpaceMouse sends 7-byte packets for motion data
        # Bytes 0: Report ID (usually 0x01 for motion, 0x03 for buttons)
        # Bytes 1-2: TX (translation X) - little endian signed 16-bit
        # Bytes 3-4: TY (translation Y)
        # Bytes 5-6: TZ (translation Z)
        # Next packet contains rotations
        
        if len(data) < 7:
            return
        
        report_id = data[0]
        
        if report_id == 0x01:  # Translation data
            self.tx = int.from_bytes(data[1:3], byteorder='little', signed=True)
            self.ty = int.from_bytes(data[3:5], byteorder='little', signed=True)
            self.tz = int.from_bytes(data[5:7], byteorder='little', signed=True)
            
        elif report_id == 0x02:  # Rotation data
            self.rx = int.from_bytes(data[1:3], byteorder='little', signed=True)
            self.ry = int.from_bytes(data[3:5], byteorder='little', signed=True)
            self.rz = int.from_bytes(data[5:7], byteorder='little', signed=True)
            
        elif report_id == 0x03:  # Button data
            button_state = data[1]
            # Button 1
            self.vjoy.set_button(1, button_state & 0x01)
            # Button 2
            self.vjoy.set_button(2, (button_state & 0x02) >> 1)
    
    def update_vjoy(self):
        """Update vJoy axes with current SpaceMouse values"""
        # Map translations to vJoy axes
        self.vjoy.set_axis(pyvjoy.HID_USAGE_X, self.normalize_value(self.tx))
        self.vjoy.set_axis(pyvjoy.HID_USAGE_Y, self.normalize_value(self.ty))
        self.vjoy.set_axis(pyvjoy.HID_USAGE_Z, self.normalize_value(self.tz))
        
        # Map rotations to vJoy rotation axes
        self.vjoy.set_axis(pyvjoy.HID_USAGE_RX, self.normalize_value(self.rx))
        self.vjoy.set_axis(pyvjoy.HID_USAGE_RY, self.normalize_value(self.ry))
        self.vjoy.set_axis(pyvjoy.HID_USAGE_RZ, self.normalize_value(self.rz))
    
    def data_handler(self, data):
        """Callback for HID data from SpaceMouse"""
        self.parse_spacemouse_data(data)
        self.update_vjoy()
    
    def run(self):
        """Main loop to read SpaceMouse and update vJoy"""
        if not self.init_vjoy():
            return
        
        if not self.find_spacemouse():
            return
        
        try:
            self.device.open()
            self.device.set_raw_data_handler(self.data_handler)
            
            print("\n" + "="*50)
            print("SpaceMouse to vJoy Driver Running!")
            print("="*50)
            print("Your SpaceMouse should now appear as a joystick")
            print("Press Ctrl+C to stop")
            print("="*50 + "\n")
            
            self.running = True
            
            while self.running:
                time.sleep(0.01)  # 100Hz update rate
                
        except KeyboardInterrupt:
            print("\n\nStopping driver...")
        except Exception as e:
            print(f"\nError: {e}")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        if self.vjoy:
            self.reset_axes()
            print("✓ vJoy axes reset")
        
        if self.device:
            self.device.close()
            print("✓ SpaceMouse disconnected")
        
        print("Driver stopped.")


if __name__ == "__main__":
    print("="*50)
    print("SpaceMouse to vJoy Virtual Joystick Driver")
    print("="*50)
    print()
    
    driver = SpaceMouseToVJoy()
    driver.run()
