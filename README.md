# RoboMap X

I’m testing whether I can map a room by turning a sensor by hand. An HC-SR04 measures distance and an MPU-6050 tracks the angle. I plan to send both readings from an Arduino Uno to a Python program over USB.

I’m still testing the sensors. Mapping and route planning are next.

[Sensor test](docs/checkpoints/CHECKPOINT-02-MPU6050-TEST.md) · [Arduino code](firmware/imu/) · [Parts](hardware/components/) · [Plan](docs/ROADMAP.md)


## Scan log validation

A small Python checker catches malformed timestamps, angles and distance values before a scan log is passed to mapping code. See the [scan log checker guide](docs/scan-log-checker.md) and [sample CSV](examples/sample_scan.csv).
