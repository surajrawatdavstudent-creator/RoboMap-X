# Checkpoint 02 — MPU-6050 Detection and Functional Test

**Status:** In progress  
**Started:** 2026-12-05

## Objective

Determine whether the MPU-6050 breakout responds over I²C before using a library, calibration routine or mapping code.

## Phase A — I²C detection

### Safety

1. Disconnect the Arduino USB cable before changing wires.
2. Do not use a battery, L298N or external supply.
3. Power the MPU breakout from the Arduino **3.3V** pin for this first test.
4. Recheck VCC and GND before reconnecting USB.
5. If any part becomes hot, smells unusual or the Arduino disconnects repeatedly, unplug USB immediately.

### Wiring

| MPU-6050 pin | Arduino Uno pin |
|---|---|
| VCC | 3.3V |
| GND | GND |
| SCL | A5 |
| SDA | A4 |

Leave XDA, XCL, AD0 and INT disconnected.

### Procedure

1. Wire the four connections while USB is disconnected.
2. Take a clear photograph showing both ends of every wire.
3. Reconnect the Arduino through USB.
4. Open `firmware/imu/i2c_scanner/i2c_scanner.ino`.
5. Select **Arduino Uno** and **COM4**.
6. Upload the sketch.
7. Open Serial Monitor and set it to **115200 baud**.
8. Record at least two complete scan cycles.

### Expected result

A normally responding module should appear at:

- `0x68` when AD0 is low/unconnected; or
- `0x69` when AD0 is high.

Detection proves I²C communication only. It does not yet prove that acceleration and gyroscope readings are correct.

### Evidence required

- clear wiring photograph;
- exact Serial Monitor output or screenshot;
- whether any board became warm;
- any upload or port error.

## Phase B — Identity and raw-motion test

This phase begins only after Phase A detects `0x68` or `0x69`. It will read the identity register and compare stationary and moved sensor values.

## Completion rule

Checkpoint 02 passes only when the sensor identity and changing raw motion readings are verified. A failed scan will be documented and troubleshot without inventing results.
