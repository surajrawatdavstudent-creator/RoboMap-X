# Checkpoint 01 — Workspace Setup and Component Verification

**Status:** In progress  
**Started:** 2026-12-05  
**Purpose:** Confirm the exact hardware and software available before any wiring or code is treated as verified.

## Success criteria

This checkpoint is complete only when:

- required components are physically identified;
- clear evidence photographs are recorded;
- module markings and visible damage are checked;
- the Arduino Uno can connect to the computer;
- the software workspace is ready;
- missing or unsafe items are listed without guessing.

No sensor-performance result is claimed in this checkpoint.

## Required hardware

| Item | Role | Current status |
|---|---|---|
| Arduino Uno | Microcontroller and USB data source | To verify |
| HC-SR04 | Distance measurement | To verify |
| MPU-6050 module | Relative rotation/orientation measurement | To verify exact board and markings |
| Breadboard | Temporary circuit assembly | To verify |
| Jumper wires | Signal and power connections | To verify |
| Data-capable USB cable | Arduino programming and serial data | To verify |
| Laptop/computer | Arduino programming and Python mapping | Available; software to verify |

## Optional hardware already available

- 16×2 LCD
- Potentiometer
- LEDs and resistors
- L298N motor driver

The geared motors, chassis and servo are outside the planned RoboMap X build. The L298N is not required for the current motor-free design.

## User actions

### 1. Prepare the work area

Use a dry, clear table. Disconnect batteries and external power. For this checkpoint, do not connect the MPU-6050 or HC-SR04 yet.

### 2. Collect the components

Place the following separately on the table:

1. Arduino Uno
2. HC-SR04
3. MPU-6050
4. Breadboard
5. Jumper wires
6. USB cable
7. Optional LCD, potentiometer, LEDs and resistors

### 3. Take evidence photographs

Take:

- one overview photograph showing all collected items;
- one clear front photograph of the MPU-6050;
- one clear back photograph of the MPU-6050;
- one clear photograph of the Arduino Uno;
- one close photograph of the HC-SR04 pin labels;
- one photograph of the USB connector/cable.

Keep faces, addresses, school details, serial numbers and other private information out of the frame. Photographs will be reviewed before anything is uploaded publicly.

### 4. Perform a visual inspection

Without powering the circuit, check for:

- bent or loose pins;
- broken solder joints;
- burn marks or corrosion;
- damaged USB connectors;
- unreadable module labels;
- loose wires or exposed copper.

Record observations honestly, including uncertainty.

### 5. Report the software state

Report whether these are already installed:

- Arduino IDE
- Python
- Visual Studio Code or another code editor
- Git (optional at this stage)

Also report the computer operating system and whether the Arduino Uno appears as a selectable port when connected by USB. Do not install random driver packages from unofficial sites.

## Evidence requested in chat

Send the six photographs listed above and answer:

1. Which software items are already installed?
2. What operating system are you using?
3. Does the Arduino power LED turn on through USB?
4. Does a port appear in the Arduino IDE?
5. Is any component visibly damaged?

## Planned repository records after verification

After the evidence is reviewed:

- update this checkpoint from **In progress** to **Complete** or **Blocked**;
- add the verified bill of materials to `hardware/components/`;
- add safe, non-identifying photographs to `media/photos/`;
- add the factual result to `docs/DEVELOPMENT-LOG.md`;
- list any required purchase separately.

## Safety note

Do not connect batteries, the L298N, motors or unknown power supplies during this checkpoint. Power only the Arduino Uno through its USB cable for the port check. Sensor wiring begins in a later checkpoint after the exact module markings are confirmed.
