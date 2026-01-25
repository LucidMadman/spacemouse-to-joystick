# Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2026-01-25

### Added
- Initial release of SpaceMouse to Xbox Controller driver
- Support for 3DConnexion Universal Receiver (0x256f:0xc652)
- Full 6DOF input support (translation + rotation)
- Automatic HID interface detection
- Xbox 360 controller emulation via ViGEmBus
- Debug tool for viewing raw SpaceMouse data
- Device finder utility
- Calibration tool for sensitivity adjustment
- Windows batch file launcher
- Comprehensive documentation

### Features
- Real-time input processing (~1000Hz polling)
- Multi-interface detection and testing
- Graceful error handling
- Support for multiple SpaceMouse models:
  - SpaceMouse Wireless (0xc62e, 0xc62f)
  - SpaceMouse Pro / Pro Wireless (0xc626, 0xc628)
  - SpaceMouse Compact (0xc627)
  - Universal Receiver (0xc652)

### Controller Mapping
- Left Stick: Strafe X/Y (translation)
- Right Stick: Yaw/Pitch (rotation)
- Triggers: Forward/Back (translation Z)
- A/B Buttons: SpaceMouse buttons 1/2
- Roll axis: Available but not mapped to controller

### Known Issues
- 3DConnexion official software conflicts with device access
- Some Universal Receiver units require movement during initialization
- Roll axis cannot be mapped (Xbox controller limitation)

### Technical Details
- Python 3.8+ required
- Dependencies: vgamepad, hidapi
- Requires ViGEmBus driver installation
- Windows 10/11 compatible

## Future Plans

### Planned for v1.1.0
- [ ] Add sensitivity profiles
- [ ] Implement deadzone configuration
- [ ] Add roll axis mapping options
- [ ] Create GUI configuration tool
- [ ] Improve calibration system
- [ ] Add logging system

### Planned for v2.0.0
- [ ] DirectInput joystick emulation (vJoy alternative)
- [ ] Multi-device support
- [ ] Custom axis mapping configuration
- [ ] Installer package
- [ ] System tray application
- [ ] Auto-start with Windows option
