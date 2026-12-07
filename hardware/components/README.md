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

## Excluded from the original baseline design

Geared motors, the car chassis and the servo are not required. The original baseline uses a manually rotated, fixed-origin sensor platform. The proposed second phase below changes that scope only if the requested hardware becomes available.

## Phase 2 — requested components (not yet acquired or tested)

The original manual-scanning prototype remains the baseline. A second phase is proposed to extend it into a mobile, wireless mapping and path-planning platform. None of the upgraded hardware or capabilities is claimed as acquired, integrated or tested.

| Requested component | Quantity | Proposed role |
|---|---:|---|
| ESP32 development board (ESP32-S3 preferred; LILYGO board with display is welcome) | 1 | Wireless telemetry, sensor acquisition and onboard control |
| MPU-6050 IMU breakout | 1 | Replacement module for relative heading and motion sensing |
| Metal-gear micro servo (MG90S or equivalent) | 1 | Controlled range-sensor scanning |
| Low-voltage DC geared motors with quadrature encoders and pre-soldered leads (matched pair) | 2 | Differential drive and wheel odometry |
| TB6612FNG dual motor-driver breakout or equivalent matched to motor stall current | 1 | Efficient bidirectional motor control |
| VL53L1X time-of-flight distance sensor breakout | 1 | Narrow-field range measurements and comparison with ultrasonic readings |
| Compatible low-voltage power system (AA NiMH pack/holder and suitable regulated supply) | 1 set | Dependable motor and logic power; sized to actual hardware |

**Proposed validation:** independently test each module, calibrate scan angles and distance sensing, measure encoder odometry and IMU drift, fuse heading and wheel measurements, compare range-sensor errors, and evaluate occupancy-grid accuracy and A* routes before attempting low-speed physical navigation in a controlled indoor test area. The existing HC-SR04 and laptop can remain useful in the upgraded design. Confirm module voltage compatibility, motor stall current, regulated power rails and mechanical fit before integration. Do not connect 5 V signals directly to ESP32 GPIO; use appropriate level shifting and separate suitable motor/servo power with a common ground.

## Electrical caution

Do not infer safe voltage levels solely from the breakout-board name or colour. Sensor wiring will be documented only after the module configuration is checked. No component in this table is recorded as electrically functional yet.
