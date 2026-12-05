# Checkpoint 01 — Workspace Setup and Component Verification

**Status:** In progress  
**Started:** 2026-12-05  
**Last evidence review:** 2026-12-05  
**Purpose:** Confirm the exact hardware and software available before any wiring or code is treated as verified.

## Success criteria

This checkpoint is complete only when:

- [x] required components are physically identified from photographs;
- [x] module markings and visible condition are reviewed;
- [ ] the data-capable USB cable is confirmed;
- [ ] the Arduino Uno connects to the computer and exposes a port;
- [ ] the software workspace is confirmed;
- [ ] missing or unsafe items are listed without guessing.

No electrical operation or sensor-performance result is claimed yet.

## Verified visual inventory

| Item | Visual identification | Condition visible in supplied photographs | Status |
|---|---|---|---|
| Arduino board | Uno-compatible board, SMD main controller, USB-B connector | No obvious burn marks, corrosion or broken connectors | Visually verified; USB test pending |
| Distance sensor | HC-SR04; pins labelled VCC, Trig, Echo, GND | Pins present; no obvious board damage | Visually verified; electrical test pending |
| IMU breakout | MPU-6050/GY-521-style board; pins labelled VCC, GND, SCL, SDA, XDA, XCL, AD0, INT | Header fitted; no obvious burn marks or broken traces | Visually verified; supply compatibility and electrical test pending |
| Breadboard | Full-size solderless breadboard with power rails | No obvious physical damage | Visually verified |
| Jumper wires | Mixed Dupont jumper wires | Present; individual continuity not tested | Visually verified |
| LCD | 16×2 character LCD module | Present; electrical test pending | Optional, visually verified |
| Potentiometer | Rotary potentiometer | Present; value not readable from overview photograph | Optional, visually verified |
| LEDs and resistors | Assorted LEDs and through-hole resistors | Present; values/quantities not fully counted | Optional, visually verified |

## Evidence received

Five photographs were reviewed:

1. overview of the available components;
2. front of the MPU-6050 breakout;
3. back of the MPU-6050 breakout;
4. Arduino Uno-compatible board;
5. HC-SR04 and its pin labels.

The photographs show no face, address or obvious identifying information. They have not yet been added to the public repository. Image metadata has not been checked.

## Important limitations

- A photograph cannot prove that a component works.
- The exact MPU breakout electrical design and safe supply arrangement are not assumed from appearance alone.
- The Arduino board's USB interface and required driver are not yet confirmed.
- Resistor values will be identified later from colour bands or measurement.
- The USB cable was not shown, so it is not yet known whether it carries data or only power.

## Remaining user actions

### 1. USB connection test

Connect only the Arduino board to the computer with the USB cable. Do not connect the HC-SR04, MPU-6050, batteries, L298N, motors or external power.

Report:

- whether the Arduino power LED turns on;
- whether Windows makes a connection sound;
- the exact entry shown under **Arduino IDE → Tools → Port**;
- any error message shown.

### 2. Software report

Report whether these are installed:

- Arduino IDE;
- Python;
- Visual Studio Code or another editor;
- Git, if known.

Also report the Windows version.

### 3. Optional final evidence

Send one photograph of the USB cable connectors. A screenshot of the Arduino IDE **Tools → Port** menu is useful, but do not include your name, email, folders or other private information.

## Completion rule

After the USB/port and software results are reviewed, this document will be marked **Complete** or **Blocked**. The first electrical sensor test will be a separate checkpoint.

## Safety note

For the current test, power only the Arduino through USB. Do not wire either sensor yet. Do not use batteries or the L298N.
