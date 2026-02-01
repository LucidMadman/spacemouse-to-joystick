# SpaceMouse to Virtual Joystick Driver

Convert your 3DConnexion SpaceMouse into a virtual Xbox 360 controller for gaming on Windows 11. Perfect for space simulators like Star Citizen, Elite Dangerous, and any game that supports gamepad input.

## Features

- ✅ Full 6 degrees of freedom (6DOF) support
- ✅ Works with 3DConnexion Universal Receiver
- ✅ Compatible with Windows 11
- ✅ No 3DConnexion software required
- ✅ Real-time input with low latency
- ✅ Easy to customize and configure
- ✅ Supports multiple SpaceMouse models

## Supported Devices

- SpaceMouse Wireless
- SpaceMouse Pro / Pro Wireless
- SpaceMouse Compact
- 3DConnexion Universal Receiver
- Other 3DConnexion devices (may require configuration)

## Requirements

### Hardware
- 3DConnexion SpaceMouse (any model)
- Windows 10/11 PC

### Software
1. **Python 3.8+** - [Download here](https://www.python.org/downloads/)
   - ⚠️ Make sure to check "Add Python to PATH" during installation
   
2. **ViGEmBus Driver** - [Download here](https://github.com/nefarius/ViGEmBus/releases/latest)
   - Download `ViGEmBus_1.22.0_x64_x86_arm64.exe`
   - Run as Administrator
   - Restart your computer after installation

3. **Python Packages** (installed via pip):
   ```bash
   py -m pip install vgamepad hidapi
   ```

## Installation

### Step 1: Install ViGEmBus Driver

1. Download [ViGEmBus](https://github.com/nefarius/ViGEmBus/releases/latest)
2. Right-click the installer → **Run as Administrator**
3. Follow the installation wizard
4. **Restart your computer**

### Step 2: Install Python Dependencies

Open Command Prompt and run:

```bash
py -m pip install vgamepad hidapi
```

### Step 3: Download the Driver

Clone this repository or download the ZIP:

```bash
git clone https://github.com/GavinViney/spacemouse-to-joystick.git
cd spacemouse-vjoy-driver
```

Or download the [ZIP file}(https://github.com/GavinViney/spacemouse-to-joystick/archive/refs/heads/main.zip) and extract it.

## Usage

### Quick Start

1. **Make sure your SpaceMouse is connected and turned on**

2. **Run the driver:**
   ```bash
   py spacemouse_xbox_v2.py
   ```

3. **You should see:**
   ```
   ✓ Virtual Xbox 360 controller created successfully
   ✓ Gamepad reset to neutral
   ✓ Found: 3Dconnexion Universal Receiver
   SpaceMouse to Xbox Controller Driver Running!
   ```

4. **Test it:** Press `Windows + R`, type `joy.cpl`, and verify the Xbox 360 Controller appears

5. **Launch your game** and configure the controller mappings

### Using with Star Citizen

1. Start the driver before launching Star Citizen
2. Launch Star Citizen
3. Go to **Options → Keybindings → Advanced Controls**
4. Look for **"Xbox 360 Controller for Windows"**
5. Map your controls:
   - **Left Stick** = Strafe Left/Right, Up/Down
   - **Right Stick** = Yaw, Pitch
   - **Triggers** = Forward/Back throttle

6. Keep the driver running while playing
7. Press `Ctrl+C` in the terminal to stop the driver when done

## Controller Mapping

The driver maps SpaceMouse movements to Xbox controller inputs as follows:

| SpaceMouse Input | Xbox Controller Output | Typical Use |
|-----------------|----------------------|-------------|
| Push/Pull Left-Right | Left Stick X | Strafe Left/Right |
| Push/Pull Up-Down | Left Stick Y | Strafe Up/Down |
| Push/Pull Forward-Back | Left/Right Triggers | Forward/Back Throttle |
| Tilt Forward-Back (Pitch) | Right Stick Y | Pitch |
| Twist Left-Right (Yaw) | Right Stick X | Yaw |
| Roll Left-Right | *(Not mapped)* | Available in games |
| Button 1 | A Button | Primary Action |
| Button 2 | B Button | Secondary Action |

## Troubleshooting

### "SpaceMouse not found"

**Solution:**
1. Make sure SpaceMouse is turned ON (check power switch)
2. Verify USB receiver is plugged in
3. Close 3DConnexion software if installed (it blocks access)
4. Try unplugging and replugging the USB receiver

### "Failed to initialize gamepad"

**Solution:**
1. Verify ViGEmBus is installed: Check Device Manager → System devices → "Virtual Gamepad Emulation Bus"
2. Restart your computer
3. Reinstall ViGEmBus driver

### "No data from interfaces"

**Solution:**
1. **Close 3DConnexion software completely**
   - Check Task Manager for any 3DConnexion processes
   - End tasks: `3DxService.exe`, `3DxWare.exe`, etc.
2. Uninstall 3DConnexion drivers (optional but recommended)
3. Move the SpaceMouse while starting the driver

### Axes not reaching full range

Run the calibration tool:

```bash
py calibrate_spacemouse.py
```

Move the SpaceMouse to its extremes in all directions, then update the `max_input` value in the driver.

## Utilities

### Debug Tool

Shows raw data from your SpaceMouse:

```bash
py debug_spacemouse.py
```

### Device Finder

Lists all connected HID devices:

```bash
py find_spacemouse.py
```

### Calibration Tool

Finds optimal sensitivity values:

```bash
py calibrate_spacemouse.py
```

## Customization

Edit `spacemouse_xbox_v2.py` to customize:

### Adjust Sensitivity

Find the `normalize_value` function and change `max_input`:

```python
def normalize_value(self, value, max_input=350):  # Increase/decrease this value
```

### Invert Axes

In the `update_gamepad` function, add negative signs:

```python
lx = -self.normalize_value(self.tx)  # Inverts left-right
```

### Change Button Mappings

In the `parse_spacemouse_data` function, change button assignments:

```python
self.gamepad.press_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_X)  # Change A to X
```

## Known Issues

- **Roll axis not mapped**: Xbox controllers don't have enough axes for full 6DOF. Map roll in-game to keyboard keys if needed.
- **3DConnexion software conflict**: The official drivers block access to the device. Close or uninstall them.
- **Universal Receiver quirks**: Some models may require moving the SpaceMouse while starting the driver to activate.

## Development

### Project Structure

```
spacemouse-vjoy-driver/
├── spacemouse_xbox_v2.py      # Main driver (USE THIS ONE)
├── debug_spacemouse.py        # Debug/diagnostic tool
├── find_spacemouse.py         # Device discovery tool
├── calibrate_spacemouse.py    # Calibration utility
├── run_spacemouse.bat         # Windows launcher
├── README.md                  # This file
├── LICENSE                    # MIT License
└── .gitignore                 # Git ignore rules
```

### Testing Changes

1. Make your modifications
2. Close the running driver (`Ctrl+C`)
3. Run the updated version
4. Test in `joy.cpl` or your game

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

### Ideas for Contributions

- Add support for more SpaceMouse models
- Implement proper roll axis mapping
- Create GUI configuration tool
- Add sensitivity profiles
- Improve calibration system
- Create installer package

## Credits

This project uses:

- **[ViGEmBus](https://github.com/nefarius/ViGEmBus)** - Virtual gamepad driver by Nefarius
- **[vgamepad](https://github.com/yannbouteiller/vgamepad)** - Python wrapper for ViGEm
- **[hidapi](https://github.com/libusb/hidapi)** - HID device communication library

Special thanks to the 3DConnexion and Star Citizen communities!

## License

MIT License - See [LICENSE](LICENSE) file for details

## Support

- **Issues:** [GitHub Issues](https://github.com/GavinViney/spacemouse-to-joystick/issues)
- **Discussions:** [GitHub Discussions](*NOT SURE WHERE THIS SHOULD POINT?*)

## FAQ

**Q: Do I need 3DConnexion software installed?**  
A: No! In fact, it's better if you don't have it installed, as it can interfere with this driver.

**Q: Will this work with Elite Dangerous / X4 / other games?**  
A: Yes! Any game that supports Xbox controller input will work.

**Q: Can I use this with my regular mouse/keyboard at the same time?**  
A: Absolutely! The SpaceMouse becomes an additional input device.

**Q: The driver stops when I close the terminal window**  
A: Yes, keep the terminal minimized while playing. Press `Ctrl+C` to stop it when done.

**Q: Can I auto-start this with Windows?**  
A: Yes! Add `run_spacemouse.bat` to your Windows Startup folder (`shell:startup`).

**Q: Does this work with other 3D mice brands?**  
A: Possibly! If it uses similar HID protocols, you may need to add the vendor/product IDs.

---

If you find this useful, please ⭐ star the repo!
