# Checkpoint 02 — MPU-6050 Detection and Functional Test

**Status:** In progress  
**Started:** 2026-12-05

## Objective

Verify that the MPU-6050 communicates over I²C and produces valid accelerometer and gyroscope data.

## Test wiring

| MPU-6050 pin | Arduino Uno pin |
|---|---|
| VCC | 3.3V |
| GND | GND |
| SCL | A5 |
| SDA | A4 |

XDA, XCL, AD0 and INT remain disconnected during the basic test.

## Completion requirements

Checkpoint 02 will be completed only when:

- an I²C address is detected;
- the identity register responds correctly;
- accelerometer and gyroscope values are produced;
- readings change logically when the sensor is moved;
- the final working code and selected evidence are saved.

Temporary screenshots, wiring checks and unsuccessful diagnostic attempts remain in the project chat and are not individually published in the repository.

## Safety

Change wiring only while USB is disconnected. Do not use batteries, the L298N or an external supply during this test.
