# Components

This file records only components supported by supplied evidence. Visual identification does not prove electrical operation.

## Core components

| Component | Identification evidence | Intended role | Verification state |
|---|---|---|---|
| Arduino Uno-compatible board | Uno layout, SMD controller and USB-B connector visible | Sensor acquisition and USB serial communication | Visually identified; USB/port test pending |
| HC-SR04 ultrasonic module | Board marking and VCC/Trig/Echo/GND labels visible | Range measurement | Visually identified; electrical test pending |
| MPU-6050 breakout | MPU-6050 marking; VCC/GND/SCL/SDA/XDA/XCL/AD0/INT labels visible; GY-521-style layout | Relative rotation/orientation sensing | Visually identified; exact electrical compatibility and operation pending |
| Solderless breadboard | Full-size board with power rails | Temporary prototyping | Visually identified |
| Dupont jumper wires | Mixed jumper bundle visible | Temporary connections | Visually identified; continuity not tested |
| USB cable | Not shown | Programming, power and serial data | Pending |

## Optional available components

| Component | Intended use | Verification state |
|---|---|---|
| 16×2 character LCD | Optional local status display | Visually identified; not tested |
| Rotary potentiometer | LCD contrast or user input | Visually identified; value not confirmed |
| Assorted LEDs | Optional indicators | Visually identified; not tested |
| Assorted resistors | LED current limiting and experiments | Present; values and quantities not yet catalogued |
| L298N motor driver | Not required by the current motor-free design | Previously reported; not part of this evidence set |

## Excluded from the current design

Geared motors, the car chassis and the servo are not required. RoboMap X currently uses a manually rotated, fixed-origin sensor platform.

## Electrical caution

Do not infer safe voltage levels solely from the breakout-board name or colour. Sensor wiring will be documented only after the module configuration is checked. No component in this table is recorded as electrically functional yet.
