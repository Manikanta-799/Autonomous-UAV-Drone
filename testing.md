# Testing and Validation

**Project owner status:** Fully tested (as reported by the project owner).

This repository does not yet contain independently verifiable measurements or test logs. Complete the table below with the actual test evidence from the project.

| Test ID | Feature | Test procedure | Expected result | Actual result / evidence |
|---|---|---|---|---|
| T-01 | YOLO object detection | Record dataset/video, classes, and conditions | Configured objects detected | Add measured precision/recall or sample outputs |
| T-02 | ArUco precision landing | Record marker size, distance, lighting, and trials | Marker detected and alignment completed | Add landing error and trial count |
| T-03 | Autonomous navigation | Record route, environment, and safety setup | UAV follows planned route | Add logs and completion rate |
| T-04 | Real-time surveillance | Record camera mode and duration | Stable video stream/recording | Add resolution, FPS, and sample |
| T-05 | Automatic charging | Record dock and battery/charger setup | Safe docking and charge sequence | Add interlock checks and evidence |
| T-06 | Obstacle avoidance | Record obstacle type, sensor, and approach conditions | Avoidance response occurs | Add trials and failure cases |
| T-07 | GPS tracking | Record receiver and sky conditions | Valid position reported | Add fix quality and error |
| T-08 | IoT monitoring | Record protocol, network, and duration | Status reaches monitoring endpoint | Add latency, uptime, and logs |

## Evidence checklist
- [ ] Test date and location/environment
- [ ] Hardware and firmware versions
- [ ] Software commit and dependency versions
- [ ] Flight logs and sensor logs (remove sensitive data)
- [ ] Screenshots or videos
- [ ] Trial count and measured results
- [ ] Known limitations and unresolved issues

Do not publish invented accuracy, range, speed, latency, endurance, or landing-error figures.
