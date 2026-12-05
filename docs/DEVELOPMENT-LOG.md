# Development log

## 2026-12-05 — MPU-6050 scan attempt 1 stalled

- **Objective:** Detect the MPU-6050 on the Arduino I²C bus.
- **Work completed:** Uploaded and opened the RoboMap X I²C scanner on COM4.
- **Observed result:** Serial Monitor printed the scanner heading and `Scanning...`, but no device address or scan-completion message appeared.
- **Issue/limitation:** The I²C transaction appears to have stalled. Wiring evidence was not supplied with the output, so the cause cannot yet be isolated. The module is not classified as faulty.
- **Next step:** Disconnect USB and inspect a clear photograph of VCC→3.3V, GND→GND, SCL→A5 and SDA→A4 before powering again.

## 2026-12-05 — Checkpoint 02 started: MPU-6050 I²C detection

- **Objective:** Determine whether the MPU-6050 responds over I²C before calibration or integration.
- **Work completed:** Added the four-wire 3.3 V test procedure and a library-free I²C scanner.
- **Observed result:** Pending user wiring and Serial Monitor evidence.
- **Issue/limitation:** Visual condition does not prove sensor operation.
- **Next step:** Wire VCC→3.3V, GND→GND, SCL→A5 and SDA→A4 with USB disconnected; then upload the scanner on COM4.

## 2026-12-05 — Checkpoint 01 completed

- **Objective:** Verify the workspace, hardware inventory and Arduino connection.
- **Work completed:** Confirmed Windows 11, Arduino IDE, Python/VS Code, Arduino USB power and COM4. The user reported no damage to components in current scope.
- **Observed result:** Workspace and Arduino computer connection passed.
- **Issue/limitation:** Sensor electrical operation remains untested.
- **Next step:** Begin individual MPU-6050 testing.

## 2026-12-05 — Checkpoint 01 visual inventory reviewed

- **Objective:** Identify the available components and check their visible condition before wiring.
- **Work completed:** Reviewed five photographs covering the component overview, both sides of the MPU-6050 breakout, the Arduino Uno-compatible board and the HC-SR04.
- **Observed result:** The core Arduino board, HC-SR04, MPU-6050 breakout, breadboard and jumper wires are present. A 16×2 LCD, potentiometer, LEDs and assorted resistors are also visible. No obvious burn marks, corrosion or broken boards are visible.
- **Issue/limitation:** Photographs do not prove electrical operation.
- **Next step:** Verify USB/port and software.

## 2026-12-03 — Project planning

Defined the proposed sensor, mapping and path-planning architecture. Implementation and experimental results are pending.

## Entry template

- Date:
- Objective:
- Work completed:
- Observed result:
- Issue/limitation:
- Next step:
