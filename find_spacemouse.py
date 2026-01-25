"""
HID Device Detector - Find your SpaceMouse
This will list all HID devices connected to your computer
"""

import hid

print("="*60)
print("Scanning for all HID devices...")
print("="*60)
print()

devices = hid.enumerate()

if not devices:
    print("No HID devices found!")
else:
    print(f"Found {len(devices)} HID device(s):\n")
    
    spacemouse_found = False
    
    for i, device in enumerate(devices, 1):
        vendor_id = device['vendor_id']
        product_id = device['product_id']
        manufacturer = device['manufacturer_string']
        product = device['product_string']
        
        print(f"Device {i}:")
        print(f"  Manufacturer: {manufacturer}")
        print(f"  Product:      {product}")
        print(f"  Vendor ID:    0x{vendor_id:04x}")
        print(f"  Product ID:   0x{product_id:04x}")
        print(f"  Path:         {device['path']}")
        
        # Check if this looks like a 3DConnexion device
        if vendor_id == 0x046d or vendor_id == 0x256f:
            print("  >>> POSSIBLE SPACEMOUSE! <<<")
            spacemouse_found = True
        
        # Check if product name mentions space/3d
        if product and ('space' in product.lower() or '3d' in product.lower()):
            print("  >>> NAME SUGGESTS SPACEMOUSE! <<<")
            spacemouse_found = True
            
        print()
    
    print("="*60)
    if spacemouse_found:
        print("✓ Possible SpaceMouse device(s) found above!")
        print("  Look for the vendor/product IDs and copy them")
    else:
        print("✗ No obvious SpaceMouse devices found")
        print("\nTroubleshooting:")
        print("  1. Make sure SpaceMouse is plugged in")
        print("  2. Try unplugging and replugging it")
        print("  3. Try a different USB port")
        print("  4. Check Windows Device Manager for unknown devices")
        print("  5. Install 3DConnexion drivers if you haven't")
    print("="*60)

input("\nPress Enter to exit...")
