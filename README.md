# RoboMap X

**Intelligent Environment Mapping and Autonomous Path Planning System**

**Status:** Planned / early development. No integrated hardware, mapping accuracy or navigation results are claimed yet.

## Objective
Develop a motor-free robotics prototype that combines ultrasonic range measurements with relative heading estimates from an MPU-6050. A manually rotated, fixed-origin sensor platform will stream readings over USB to a Python application. The application will construct an approximate occupancy map and plan routes through observed free space.

## Scope
- Arduino Uno, HC-SR04, MPU-6050, breadboard, jumpers and laptop.
- Manual scanning fixture; no geared motor or servo.
- Python-based processing, mapping, visualization and A* pathfinding.
- Unknown regions remain unknown; navigation is simulated, not physical robot movement.
- Dynamic replanning is a stretch goal, not an implemented feature.
- Verify the module's electrical compatibility before wiring.

## Proposed hardware upgrade — pending component availability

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

## Milestones
- [ ] Independent sensor tests
- [ ] Distance and orientation calibration
- [ ] USB serial acquisition
- [ ] Polar-to-Cartesian transformation
- [ ] Occupancy grid and visualization
- [ ] Pathfinding and algorithm tests
- [ ] Real experiments and documented results
- [ ] Demonstration and retrospective

## Repository index
- [`hardware/components/`](hardware/components/README.md) — Bill of materials, module markings, pinouts, electrical compatibility and datasheets.
- [`hardware/wiring/`](hardware/wiring/README.md) — Verified circuit diagrams, connection tables, power-distribution notes and wiring revisions.
- [`hardware/mechanical/`](hardware/mechanical/README.md) — Manually rotated scanning fixture, mounting dimensions, angular reference and photographs; no motors.
- [`firmware/ultrasonic/`](firmware/ultrasonic/README.md) — HC-SR04 distance acquisition, timeout handling and raw sensor tests.
- [`firmware/imu/`](firmware/imu/README.md) — MPU-6050 register access, sampling, bias calibration and rotation estimation.
- [`firmware/communication/`](firmware/communication/README.md) — USB serial frame format, timing, sequence numbers and error handling.
- [`firmware/integration/`](firmware/integration/README.md) — Integrated Arduino sketch, scan control and optional LCD/status indicators.
- [`software/acquisition/`](software/acquisition/README.md) — Python serial receiver, parser, data validation and recording.
- [`software/perception/`](software/perception/README.md) — Filtering, coordinate conversion, relative-heading estimation and sensor uncertainty handling.
- [`software/mapping/`](software/mapping/README.md) — Occupancy grid, free/occupied/unknown cells and repeated scan integration.
- [`software/planning/`](software/planning/README.md) — A* and baseline algorithms, configurable clearance and optional replanning.
- [`software/dashboard/`](software/dashboard/README.md) — Real-time map display, controls, start/goal input and route rendering.
- [`calibration/distance/`](calibration/distance/README.md) — Known-distance reference tables and ultrasonic error analysis.
- [`calibration/orientation/`](calibration/orientation/README.md) — Gyroscope bias, reference-angle measurements and drift evaluation.
- [`data/raw/`](data/raw/README.md) — Original non-identifying measurement logs; preserve raw values and metadata.
- [`data/processed/`](data/processed/README.md) — Cleaned scans, transformed points and grid exports; retain provenance.
- [`experiments/protocols/`](experiments/protocols/README.md) — Repeatable test setups, reference layouts, trial plans and acceptance criteria.
- [`experiments/results/`](experiments/results/README.md) — Measured errors, pathfinding metrics, comparison charts and limitations; no fabricated results.
- [`tests/`](tests/README.md) — Firmware test records and Python unit/integration tests for parsing, mapping and path planning.
- [`docs/`](docs/README.md) — Architecture, mathematical derivations, requirements, roadmap, development log and references.
- [`media/photos/`](media/photos/README.md) — Real hardware/build photographs; remove identifying details and location metadata before public upload.
- [`media/demos/`](media/demos/README.md) — Actual demonstration clips or links, with descriptions and dates.
- [`media/diagrams/`](media/diagrams/README.md) — Architecture, signal flow, wiring and explanatory visual assets.

## Development principles
Commit actual work as it is completed. Distinguish planned, simulated and measured results. Record uncertainty and unsuccessful experiments. Public media and datasets should contain no private or identifying details.

## License
MIT. See [LICENSE](LICENSE).
