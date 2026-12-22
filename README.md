

# Misty II – Two-Finger Gripper & QR Card Recognition for Planning Poker
# Misty II – Zweifinger-Greifer & QR-Kartenerkennung für Planning Poker

**Institution:** Berliner Hochschule für Technik (BHT) – Labor für Kommunikation  
**Module / Modul:** Praxisphase  
**Supervisor / Betreuung:** Prof. Dr. Ilona Buchem  

---

## 🇬🇧 English – Project Overview

This repository contains all mechanical CAD models, Arduino firmware, Python control/vision scripts, and demonstration media developed to enable the social robot **Misty II** to participate autonomously in **Planning Poker** sessions.

### Repository Contents

* **`cad/` – Mechanical Design (Gripper & Shoulder Adapter)**
  * SolidWorks part/assembly files (`.SLDPRT`, `.SLDASM`) and 3D-printable `.STL` files for the two-finger gripper variants, gears, TPU motor enclosure, and Misty II shoulder mounting adapter.
* **`media/` – Demonstration Video (*Video zum Misty-Greifer*)**
  * Video demonstration showing the gripper assembly, finger/elbow actuation, and Misty II QR-code card recognition.
* **`firmware/` – Arduino Microcontroller Code**
  * C++ firmware (`motor_control.ino`) for the **Arduino Nano 33 BLE Sense** (mounted on the Tiny Machine Learning Shield) to control both MG996R servo motors via PWM (`Pin D11` & `Pin D12`, `9600 baud`).
* **`python/` – Python Control & Computer Vision Scripts**
  * `motor_control.py`: Controls **Motor 1** (`D11`) to open and close the gripper fingers and **Motor 2** (`D12`) for the vertical Y-axis (pitch) movement of the gripper assembly via serial commands.
  * `qr_codes.py`: Generates a printable A4 PDF (`planning_poker_cards.pdf`) containing all 12 Planning Poker cards (`59 mm × 91 mm`) with embedded JSON QR codes (`ERROR_CORRECT_H`) and supports CLI image decoding.
  * `test_qr_recognition.py`: Verifies QR-code recognition and JSON payload validation in software; allows scanning card image paths via Windows PowerShell and printing the decoded card value in the terminal.
  * `misty_camera_qr_detector.py`: Connects to **Misty II** over Wi-Fi (`mistyPy`), activates her head camera QR detector (`Events.QrTagDetection`), changes her chest LED upon detection, and prints the recognized card value in the Python output terminal.

### Quick Start (Windows PowerShell)

```powershell
# 1. Generate printable A4 PDF with Planning Poker QR codes
python python/qr_codes.py

# 2. Scan a card image path and print the recognized card value in terminal
python python/qr_codes.py --recognize path\(\to\card_image.\)png

# 3. Run automated QR recognition unit tests
python -m unittest python/test_qr_recognition.py

# 4. Run gripper finger & Y-axis elbow movement sequence (Arduino on COM6)
python python/motor_control.py

# 5. Start live QR-code detection using Misty II's head camera
python python/misty_camera_qr_detector.py
```

---

## 🇩🇪 Deutsch – Projektübersicht

Dieses Repository enthält alle mechanischen CAD-Modelle, die Arduino-Firmware, die Python-Steuerungs- und Bildverarbeitungsskripte sowie das Demonstrationsvideo, um den sozialen Roboter **Misty II** als aktiven Teilnehmer in **Planning-Poker**-Sitzungen einzubinden.

### Inhalt des Repositories

* **`cad/` – Mechanische Konstruktion (Greifer & Schulteradapter)**
  * SolidWorks-Einzelteil- und Baugruppendateien (`.SLDPRT`, `.SLDASM`) sowie druckfertige `.STL`-Dateien für den Zweifinger-Greifer, die Zahnräder, das TPU-Motorgehäuse und den Schulteradapter für Misty II.
* **`media/` – Demonstrationsvideo (*Video zum Misty-Greifer*)**
  * Videodokumentation des aufgebauten Greifers, der Finger- und Ellenbogenbewegung sowie der QR-Code-Erkennung mit Misty II.
* **`firmware/` – Arduino-Mikrocontroller-Code**
  * C++-Firmware (`Servo.h`) für den **Arduino Nano 33 BLE Sense** (mit Tiny Machine Learning Shield) zur PWM-Ansteuerung der beiden MG996R-Servomotoren (`Pin D11` & `Pin D12`, `9600 Baud`).
* **`python/` – Python-Skripte für Motorsteuerung & Bildverarbeitung**
  * `motor_control.py`: Steuert **Motor 1** (`D11`) zum Öffnen und Schließen der Greiffinger sowie **Motor 2** (`D12`) für die vertikale Bewegung (Y-Achse / Pitch) der Greiferbaugruppe über die serielle Schnittstelle.
  * `qr_codes.py`: Erzeugt eine druckfertige DIN-A4-PDF-Vorlage (`planning_poker_cards.pdf`) aller zwölf Planning-Poker-Karten (`59 mm × 91 mm`) mit eingebetteten JSON-QR-Codes (`ERROR_CORRECT_H`) und unterstützt die Dekodierung über die Kommandozeile.
  * `test_qr_recognition.py`: Überprüft die QR-Code-Erkennung und JSON-Validierung softwareseitig; ermöglicht das Scannen von Bildpfaden über die Windows PowerShell mit direkter Ausgabe des erkannten Kartenwerts im Terminal.
  * `misty_camera_qr_detector.py`: Verbindet sich per WLAN (`mistyPy`) mit **Misty II**, aktiviert den QR-Detektor der Kopfkamera (`Events.QrTagDetection`), wechselt die Brust-LED bei Erkennung und gibt den erkannten Kartenwert im Python-Terminal aus.

### Schnellstart (Windows PowerShell)

```powershell
# 1. Druckfertige A4-PDF-Vorlage mit Planning-Poker-QR-Codes generieren
python python/qr_codes.py

# 2. Kartenbild über Dateipfad scannen und Kartenwert im Terminal ausgeben
python python/qr_codes.py --recognize Pfad\zum\Kartenbild.png

# 3. Automatisierte Unit-Tests für die QR-Code-Erkennung ausführen
python -m unittest python/test_qr_recognition.py

# 4. Greiffinger- und Y-Achsen-Bewegungssequenz starten (Arduino an COM6)
python python/motor_control.py

# 5. Live-QR-Code-Erkennung über die Kopfkamera von Misty II starten
python python/misty_camera_qr_detector.py
```
