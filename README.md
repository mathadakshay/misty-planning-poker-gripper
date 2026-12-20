

https://github.com/user-attachments/assets/f390631f-7d82-4409-9119-55b46a922180

# misty-planning-poker-gripper
Two-finger servo gripper, SolidWorks CAD models, Arduino Nano 33 BLE Sense firmware, and Python/Misty II QR-code recognition for autonomous Planning Poker (BHT Berlin – Labor für Kommunikation).

# Misty II – Two-Finger Gripper & QR Card Recognition for Planning Poker

**Praxisphase Project – Berliner Hochschule für Technik (BHT), Labor für Kommunikation**  
**Supervisor:** Prof. Dr. Ilona Buchem  

## Project Overview
This repository contains the complete mechanical CAD files, Arduino microcontroller firmware, and Python control/vision software required to rebuild and operate a two-finger robotic gripper for the social robot **Misty II** to participate autonomously in **Planning Poker** sessions.

## Repository Structure
* `cad/` – SolidWorks part/assembly files (`.SLDPRT`, `.SLDASM`) and 3D-printable `.STL` files (gripper variants, spur gears, TPU motor enclosure, and Misty II shoulder adapter).
* `firmware/` – Arduino Nano 33 BLE Sense C++ sketch (`Servo.h`) for PWM control of the finger motor (`Pin D11`) and elbow motor (`Pin D12`) at `9600 baud`.
* `python/` – Python scripts for serial motor sequencing (`gripper_v2.py`, `run_sequence.py`), A4 Planning Poker QR-card PDF generation (`qr_codes.py`), automated unit tests (`test_qr_recognition.py`), and live Misty II QR tag detection (`misty_camera_qr_detector.py`).
* `docs/` – Printable A4 PDF sheet (`planning_poker_cards.pdf`) containing all 12 Planning Poker cards (`59 mm × 91 mm`, `ERROR_CORRECT_H`).

## Hardware & Wiring Summary
* **Robot:** Misty II (`mistyPy` SDK over Wi-Fi)
* **Microcontroller:** Arduino Nano 33 BLE Sense + Tiny Machine Learning Shield (`COM6 @ 9600 baud`)
* **Actuators:** 2× MG996R Digital Servo Motors (`Pin D11` = Gripper Fingers, `Pin D12` = Elbow Joint)
* **Power Supply:** External `5 V DC / 2 A` power adapter with Common Ground shared with the TinyML Shield `GND` pin

*(Note: Full CAD, firmware, and Python source files are being uploaded as part of the final project documentation.)*

