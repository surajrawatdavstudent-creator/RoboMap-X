# Checkpoint 02 — MPU-6050 Detection and Functional Test

**Status:** In progress — troubleshooting required  
**Started:** 2026-12-05

## Objective

Determine whether the MPU-6050 breakout responds over I²C before using a library, calibration routine or mapping code.

## Phase A — I²C detection

### Required wiring

| MPU-6050 pin | Arduino Uno pin |
|---|---|
| VCC | 3.3V |
| GND | GND |
| SCL | A5 |
| SDA | A4 |

XDA, XCL, AD0 and INT must remain disconnected.

## Attempt 1 evidence — 2026-12-05

- Arduino IDE was connected through COM4.
- The sketch printed `RoboMap X - I2C Scanner` and `Scanning...`.
- No address, completion message or `No I2C devices found` message appeared in the supplied evidence.
- This is not a normal completed scan; it suggests that the scanner stalled during an I²C transaction.
- The result is **inconclusive**. The MPU-6050 has not been classified as working or faulty.
- The user was instructed to disconnect USB before inspecting or changing wires.

### Likely causes to check

1. SDA and SCL reversed or placed on the wrong Arduino pins.
2. VCC/GND connection error.
3. Loose jumper or poor header contact.
4. SDA or SCL held low by the module or a short.
5. Less likely: damaged module.

A clear wiring photograph is required before the circuit is powered again.

### Safety

- Change wiring only with USB disconnected.
- Do not use a battery, L298N or external supply.
- Use the Arduino 3.3V pin for this diagnostic.
- If anything becomes warm, smells unusual or repeatedly disconnects, remove USB immediately.

## Expected successful result

A responding module normally appears at `0x68`, or at `0x69` when AD0 is high. Address detection proves communication only; raw motion values must still be tested.

## Phase B — Identity and raw-motion test

This phase begins only after Phase A completes and detects `0x68` or `0x69`.

## Completion rule

Checkpoint 02 passes only when sensor identity and changing raw motion readings are verified. Unsuccessful attempts remain documented.
