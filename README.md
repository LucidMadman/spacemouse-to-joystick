currently in development


# SpaceMouse to vJoy Driver

Convert your 3DConnexion SpaceMouse into a standard Windows joystick using vJoy virtual driver. Perfect for using SpaceMouse in games like Star Citizen, Elite Dangerous, or any application that supports joystick input.

## Features

- ✅ Maps all 6 degrees of freedom (6DOF) to vJoy axes
- ✅ Button support (2 buttons on SpaceMouse Wireless)
- ✅ Real-time input with 100Hz update rate
- ✅ Easy to customize sensitivity and axis mapping
- ✅ Supports multiple SpaceMouse models (Wireless, Pro, Compact)
- ✅ Minimal CPU usage
- ✅ Works with Star Citizen and other games

## Setup Guide

## Prerequisites

### 1. Install vJoy
- Download from: https://sourceforge.net/projects/vjoystick/
- Run the installer
- After installation, open "Configure vJoy" from Start Menu
- Configure Device 1 with:
  - ✓ Enable vJoy Device
  - Axes: 6 (X, Y, Z, Rx, Ry, Rz)
  - Buttons: 2 (or more if you want)
  - Click "Apply"

### 2. Install Python 3.8+
- Download from: https://www.python.org/downloads/
- During installation, check "Add Python to PATH"

### 3. Install Python Dependencies
Open Command Prompt or PowerShell and run:

```bash
pip install pywinusb pyvjoy
```

## Running the Driver

### Method 1: Using the Batch File
1. Double-click `run_spacemouse_driver.bat`

### Method 2: Using Command Line
1. Open Command Prompt or PowerShell
2. Navigate to the folder containing the script
3. Run: `python spacemouse_vjoy_driver.py`

## Usage

1. Make sure your SpaceMouse is connected
2. Run the driver using one of the methods above
3. You should see:
   ```
   ✓ vJoy Device 1 initialized successfully
   ✓ Found: SpaceMouse Wireless
   ✓ All axes reset to center
   
   SpaceMouse to vJoy Driver Running!
   Your SpaceMouse should now appear as a joystick
   Press Ctrl+C to stop
   ```

4. Your SpaceMouse will now appear as "vJoy Device" in Windows
5. Open Star Citizen (or any game) and configure it to use the vJoy joystick
6. Press Ctrl+C in the terminal to stop the driver

## Testing the Virtual Joystick

1. Open Windows "Set up USB game controllers"
   - Press Windows key + R
   - Type: `joy.cpl`
   - Press Enter

2. You should see "vJoy Device" listed

3. Select it and click "Properties"

4. Move your SpaceMouse around - you should see the axes moving in the test window

## Troubleshooting

### "Failed to initialize vJoy"
- Make sure vJoy is installed
- Run "Configure vJoy" and ensure Device 1 is enabled
- Try restarting your computer

### "SpaceMouse not found"
- Make sure your SpaceMouse is plugged in
- Check Device Manager to see if it's recognized
- Try unplugging and replugging the USB receiver
- Install 3DConnexion drivers if needed

### "ModuleNotFoundError: No module named 'pywinusb'"
- Run: `pip install pywinusb pyvjoy`
- Make sure you're using the same Python installation that you added to PATH

### Game doesn't recognize the joystick
- Some games need to be restarted to detect new controllers
- Make sure the driver is running BEFORE you start the game
- Check the game's controller settings

## For Star Citizen

1. Start the driver
2. Launch Star Citizen
3. Go to Options > Keybindings > Advanced Controls Customization
4. Look for "vJoy Device" in the controller list
5. Map the axes:
   - Axis 1 (X) → Strafe Left/Right
   - Axis 2 (Y) → Strafe Up/Down
   - Axis 3 (Z) → Roll
   - Axis 4 (Rx) → Pitch
   - Axis 5 (Ry) → Yaw
   - Axis 6 (Rz) → Strafe Forward/Back

## Auto-start on Windows Boot (Optional)

1. Press Windows + R
2. Type: `shell:startup` and press Enter
3. Create a shortcut to `run_spacemouse_driver.bat` in this folder
4. The driver will now start automatically when Windows starts

## Customization

You can edit `spacemouse_vjoy_driver.py` to:
- Adjust sensitivity by changing `max_input` value (line 109)
- Invert axes by multiplying values by -1
- Remap which SpaceMouse axis goes to which vJoy axis
- Add deadzone filtering
- Change update rate (line 160)

## Notes

- Keep the driver running while using your SpaceMouse in games
- The driver uses minimal CPU resources
- You can minimize the window but don't close it
- The 3DConnexion software doesn't need to be running (but can be)

## Credits

This project uses:
- [vJoy](https://sourceforge.net/projects/vjoystick/) - Virtual joystick driver by Shaul Eizikovich
- [pyvjoy](https://github.com/tidzo/pyvjoy) - Python interface for vJoy
- [pywinusb](https://github.com/rene-aguirre/pywinusb) - USB HID communications library

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Share your custom configurations

## License

MIT License - See LICENSE file for details

## Support

If you find this useful, please ⭐ star the repo on GitHub!

For issues or questions, please open an issue on GitHub.
