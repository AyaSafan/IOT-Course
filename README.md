# IoT Course - Lab Repository

This repository contains hands-on laboratory exercises for an Internet of Things (IoT) course, covering various IoT concepts, sensors, cloud platforms, and communication protocols using Raspberry Pi.

## 📁 Project Structure

```
IOT-Course/
├── lab1/          # Tutorial materials and introduction
├── lab2/          # Raspberry Pi setup and basic LED control
├── lab3/          # Adafruit sensors and GPIO interfacing
├── lab4/          # Adafruit MCP3008 ADC and cloud connectivity
├── lab5/          # Inter-Process Communication (IPC) using message queues
├── lab6/          # Blynk cloud platform integration
└── lab9/          # Flask web application for IoT
```

## 🔧 Labs Overview

### Lab 1: Introduction
- Tutorial materials and course introduction
- Getting started with IoT concepts

### Lab 2: Raspberry Pi Basics
- Raspberry Pi boot configuration
- Basic GPIO programming
- LED blinking example
- SSH and WiFi setup

**Files:**
- `LED_blink.py` - Basic LED control using RPi.GPIO
- `RPI boot/` - Configuration files for Raspberry Pi setup

### Lab 3: Adafruit Sensors
- Interfacing with various sensors using Adafruit libraries
- LED control via Adafruit IO
- Ultrasonic distance sensor
- Touch sensor
- Water level sensor
- Sound sensor

**Files:**
- `LED_adafruit.py` - LED control with Adafruit IO
- `ultrasonic_sensor_adafruit.py` - Ultrasonic sensor with Adafruit
- `touch_sensor_adafruit.py` - Touch sensor implementation
- `waterlevel.py` - Water level monitoring
- `sound.py` - Sound sensor example

### Lab 4: ADC and Cloud Connectivity
- Adafruit MCP3008 ADC (Analog-to-Digital Converter)
- Cloud data logging with Adafruit IO
- Temperature monitoring
- Water level monitoring with cloud integration

**Files:**
- `Adafruit_MCP3008/` - ADC library and examples
- `adafruit-cosm-temp.py` - Temperature monitoring with cloud
- `adafruit-waterlevel.py` - Water level with cloud integration

### Lab 5: Inter-Process Communication
- Message queues in C
- Simple and multi-message queue examples
- Inter-process communication on Linux/Raspberry Pi

**Files:**
- `IPC_MSG-QUEUES/` - Message queue examples
  - `simple-msg/` - Basic message queue
  - `multi-msgs/` - Multiple message queue example

### Lab 6: Blynk Platform
- Integration with Blynk cloud platform
- Remote device control
- Sensor data visualization
- REST API integration

**Files:**
- `blynk-lab.py` - Basic Blynk integration
- `blynk-led-compelete.py` - LED control via Blynk
- `blynk-ultrasonic_sensor.py` - Ultrasonic sensor with Blynk

### Lab 9: Web Applications
- Flask web application for IoT
- Web-based device control and monitoring

**Files:**
- `flask_app.zip` - Flask application package

## 📋 Requirements

### Hardware
- Raspberry Pi (any model with GPIO pins)
- Various sensors (LED, ultrasonic, touch, water level, sound)
- Adafruit MCP3008 ADC (for Lab 4)
- Jumper wires and breadboard

### Software Dependencies

#### Python Libraries
```bash
pip install RPi.GPIO
pip install Adafruit-IO
pip install requests
pip install flask
```

#### System Requirements
- Raspberry Pi OS (or compatible Linux distribution)
- GCC compiler (for Lab 5 C programs)
- Python 3.x

## 🚀 Getting Started

### 1. Raspberry Pi Setup

1. Flash Raspberry Pi OS to SD card
2. Enable SSH by creating an empty `ssh` file in the boot partition
3. Configure WiFi by editing `wpa_supplicant.conf` in the boot partition
4. Boot the Raspberry Pi and connect via SSH

### 2. Install Dependencies

```bash
# Update system
sudo apt-get update
sudo apt-get upgrade

# Install Python and pip
sudo apt-get install python3-pip

# Install GPIO library
sudo apt-get install python3-rpi.gpio

# Install Python packages
pip3 install Adafruit-IO requests flask
```

### 3. Configure Adafruit IO (for Labs 3, 4)

1. Create an account at [adafruit.io](https://io.adafruit.com)
2. Get your Adafruit IO key and username
3. Update the credentials in the Python scripts:
   ```python
   ADAFRUIT_IO_KEY = 'YOUR_KEY_HERE'
   ADAFRUIT_IO_USERNAME = 'YOUR_USERNAME_HERE'
   ```

### 4. Configure Blynk (for Lab 6)

1. Create an account at [blynk.cloud](https://blynk.cloud)
2. Create a new project and get your authentication token
3. Update the token in the Blynk scripts:
   ```python
   token = "YOUR_TOKEN_HERE"
   ```

## 💡 Usage Examples

### Basic LED Blink (Lab 2)
```bash
cd lab2
python3 LED_blink.py
```

### Adafruit IO LED Control (Lab 3)
```bash
cd lab3
python3 LED_adafruit.py
```

### Blynk Integration (Lab 6)
```bash
cd lab6
python3 blynk-lab.py
```

### Compile and Run C Programs (Lab 5)
```bash
cd lab5/IPC_MSG-QUEUES/simple-msg
gcc sender.c -o sender
gcc receiver.c -o receiver
./sender
./receiver
```

## 📝 Notes

- **GPIO Pin Configuration**: Most examples use physical pin numbering. Refer to Raspberry Pi pinout diagrams for pin mapping.
- **Permissions**: Some GPIO operations may require sudo privileges. Consider adding your user to the `gpio` group.
- **Sensor Wiring**: Refer to the lab presentations (`.pptx` files) for wiring diagrams and connections.


## 📚 Additional Resources

- [Raspberry Pi Documentation](https://www.raspberrypi.com/documentation/)
- [Adafruit IO Documentation](https://learn.adafruit.com/adafruit-io)
- [Blynk Documentation](https://docs.blynk.io/)
- [RPi.GPIO Documentation](https://sourceforge.net/projects/raspberry-gpio-python/)

## 🤝 Contributing

This is an educational repository. Feel free to:
- Report issues
- Suggest improvements
- Add documentation
- Share your implementations

## 📧 Contact

For questions or issues related to the course materials, please refer to the course documentation or contact your instructor.

---

**Note**: This repository is part of an IoT course curriculum. Ensure you have proper hardware setup and follow safety guidelines when working with electronic components.

