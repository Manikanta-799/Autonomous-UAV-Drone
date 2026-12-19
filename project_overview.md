# Project Overview

## Purpose
Develop an autonomous UAV using a Raspberry Pi onboard computer and integrated perception, navigation, telemetry, surveillance, landing, and charging capabilities.

## Confirmed features
1. YOLO object detection
2. ArUco precision landing
3. Autonomous navigation
4. Real-time surveillance
5. Automatic charging
6. Obstacle avoidance
7. GPS tracking
8. IoT monitoring

## Design approach
The Raspberry Pi performs onboard high-level computation. Camera and sensor inputs feed perception and navigation modules. GPS and IoT components support location awareness and remote monitoring. Landing-marker detection assists alignment with the designated landing area. Docking/charging behavior is managed by a separate safety-validated subsystem.

## Information to complete
- Raspberry Pi model and operating system
- Camera and lens
- YOLO model family, weights, classes, and runtime
- Flight controller and communication interface (if separate from the Pi)
- GPS and obstacle sensor models
- IoT protocol and dashboard/cloud service
- Docking and charging hardware
- Test dates, environment, and measured results
