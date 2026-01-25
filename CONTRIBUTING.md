# Contributing to SpaceMouse to Virtual Joystick Driver

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:

1. **Clear title** describing the problem
2. **Steps to reproduce** the issue
3. **Expected behavior** vs actual behavior
4. **System information:**
   - Windows version
   - Python version
   - SpaceMouse model
   - Driver version
5. **Relevant error messages or logs**

### Suggesting Enhancements

Enhancement suggestions are welcome! Please include:

1. **Clear description** of the feature
2. **Use case** - why is this useful?
3. **Possible implementation** approach (optional)

### Pull Requests

1. **Fork** the repository
2. **Create a branch** for your feature (`git checkout -b feature/amazing-feature`)
3. **Make your changes**
4. **Test thoroughly**:
   - Test with your SpaceMouse
   - Verify in `joy.cpl`
   - Test in at least one game
5. **Commit** with clear messages
6. **Push** to your fork
7. **Open a Pull Request**

## Development Setup

### Prerequisites

```bash
# Install dependencies
py -m pip install vgamepad hidapi

# Install ViGEmBus driver
# Download from: https://github.com/nefarius/ViGEmBus/releases
```

### Running Tests

```bash
# Test basic functionality
py spacemouse_xbox_v2.py

# Debug mode
py debug_spacemouse.py

# Find devices
py find_spacemouse.py
```

## Code Style

### Python Style Guide

- Follow PEP 8 guidelines
- Use descriptive variable names
- Add comments for complex logic
- Include docstrings for functions

### Example:

```python
def parse_spacemouse_data(self, data):
    """
    Parse raw HID data from SpaceMouse
    
    Args:
        data: Raw byte array from HID device
        
    Returns:
        None (updates internal state)
    """
    if not data:
        return
    
    # Parse translation axes (bytes 1-6)
    self.tx = int.from_bytes(data[1:3], byteorder='little', signed=True)
```

## Adding Support for New Devices

If you want to add support for a new SpaceMouse model:

1. **Find the device IDs:**
   ```bash
   py find_spacemouse.py
   ```

2. **Add to the device list** in `spacemouse_xbox_v2.py`:
   ```python
   SPACEMOUSE_PRODUCT_IDS = [
       # ... existing IDs ...
       0xYOUR_ID,  # Your SpaceMouse Model
   ]
   ```

3. **Test the data format** with debug tool:
   ```bash
   py debug_spacemouse.py
   ```

4. **Update the parser** if needed (if data format differs)

5. **Update documentation** (README.md, this file)

6. **Submit a PR** with your changes

## Testing Checklist

Before submitting a PR, verify:

- [ ] Code runs without errors
- [ ] SpaceMouse is detected correctly
- [ ] All 6 axes respond in `joy.cpl`
- [ ] Buttons work correctly
- [ ] No regression in existing functionality
- [ ] Documentation is updated
- [ ] Code follows style guidelines

## Areas for Contribution

### High Priority
- GUI configuration tool
- Installer package
- DirectInput/vJoy support
- Sensitivity profiles
- Deadzone configuration

### Medium Priority
- System tray application
- Auto-start with Windows
- Logging system
- Multiple device support
- Axis remapping UI

### Low Priority
- Icon/branding
- Video tutorials
- Game-specific presets
- Localization

## Questions?

- Open a [Discussion](https://github.com/yourusername/spacemouse-vjoy-driver/discussions)
- Check existing [Issues](https://github.com/yourusername/spacemouse-vjoy-driver/issues)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
