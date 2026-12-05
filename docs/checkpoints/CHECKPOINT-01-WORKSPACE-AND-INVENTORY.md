# Checkpoint 01 — Workspace Setup and Component Verification

**Status:** Complete  
**Started:** 2026-12-05  
**Completed:** 2026-12-05

## Verified results

- Required components were identified from clear photographs.
- No visible damage was reported or observed on the components in current scope.
- The Arduino Uno-compatible board powers on through its USB cable.
- Windows 11 detects the board on **COM4**.
- Arduino IDE is installed.
- Python is installed and available through the user's VS Code setup.
- The available USB cable carries data because the board exposes COM4.

## Verified visual inventory

| Item | Status |
|---|---|
| Arduino Uno-compatible board | Visually intact; powers through USB; COM4 confirmed |
| HC-SR04 | Visually intact; electrical test pending |
| MPU-6050/GY-521-style breakout | Visually intact; electrical test moved to Checkpoint 02 |
| Breadboard and jumper wires | Available |
| 16×2 LCD and potentiometer | Available; optional and untested |
| LEDs and resistors | Available; values/quantities not fully catalogued |

## Evidence limitations

Checkpoint 01 confirms the workspace, computer connection and visible inventory. It does not claim that either sensor produces valid measurements.

## Outcome

**PASS.** Development can continue to individual sensor tests. The first sensor test is the MPU-6050 I²C detection procedure in Checkpoint 02.
