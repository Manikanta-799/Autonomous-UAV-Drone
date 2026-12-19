# Autonomous UAV Drone Using Raspberry Pi, AI & IoT

An autonomous unmanned aerial vehicle (UAV) project combining Raspberry Pi-based onboard computing, YOLO object detection, ArUco-assisted precision landing, autonomous navigation, obstacle avoidance, GPS tracking, real-time surveillance, IoT monitoring, and an automatic charging/docking concept.

> **Project status:** Reported as fully tested by the project owner. This repository documents the confirmed feature set. Hardware models, software versions, measured performance, and test evidence should be filled in from the actual build before publication.

## Overview

The UAV is designed to perform flight and monitoring tasks with reduced manual intervention. The Raspberry Pi acts as the onboard computing platform for perception and high-level application logic. Camera frames can be processed for object detection and landing-marker recognition, while navigation and telemetry components provide flight-state and location information.

The exact flight-control interface, sensors, communications protocol, charging hardware, and software versions are build-specific and must be recorded in the configuration files.

## Confirmed project capabilities

- **YOLO object detection:** detects configured object classes from camera frames.
- **ArUco precision landing:** detects a visual marker to support landing alignment.
- **Autonomous navigation:** follows a configured autonomous navigation workflow.
- **Real-time surveillance:** captures and processes live camera imagery.
- **Automatic charging:** supports the project's automatic docking/charging feature.
- **Obstacle avoidance:** detects obstacles and supports avoidance behavior.
- **GPS tracking:** obtains and reports UAV location.
- **IoT monitoring:** provides remote telemetry/status monitoring.

## System architecture

```mermaid
flowchart TD
    A[Camera and onboard sensors] --> B[Raspberry Pi]
    B --> C[YOLO object detection]
    B --> D[ArUco marker detection]
    B --> E[Navigation and obstacle logic]
    F[GPS receiver] --> B
    E --> G[Flight-control interface]
    G --> H[UAV propulsion and flight]
    B --> I[IoT telemetry / monitoring]
    D --> E
    H --> J[Landing / docking station]
    J --> K[Automatic charging system]
```

The diagram is a logical overview, not a wiring diagram. Confirm the actual flight-controller interface and charging safety interlocks in `docs/hardware.md` before using it as an implementation schematic.

## Repository structure

```text
Autonomous-UAV-Drone/
├── README.md
├── requirements.txt
├── .gitignore
├── config/
│   └── config.example.yaml
├── src/
│   ├── main.py
│   ├── perception/
│   │   ├── yolo_detector.py
│   │   └── aruco_landing.py
│   ├── navigation/
│   │   ├── navigator.py
│   │   └── obstacle_avoidance.py
│   ├── telemetry/
│   │   ├── gps_tracker.py
│   │   └── iot_monitor.py
│   └── charging/
│       └── docking_manager.py
├── docs/
│   ├── project_overview.md
│   ├── system_architecture.md
│   ├── hardware.md
│   ├── software_setup.md
│   ├── operation_and_safety.md
│   └── testing.md
├── tests/
│   └── README.md
└── assets/
    └── README.md
```

## Getting started

### 1. Requirements

- Raspberry Pi (record exact model and OS in `docs/hardware.md`)
- Camera compatible with the selected Raspberry Pi camera stack
- UAV airframe, propulsion, power system, and flight-control hardware
- GPS receiver and any obstacle-detection sensors used in the build
- Landing marker and compatible docking/charging hardware, if fitted

### 2. Clone the repository

```bash
git clone https://github.com/<your-username>/Autonomous-UAV-Drone.git
cd Autonomous-UAV-Drone
```

### 3. Create a Python environment

```bash
python3 -m venv .venv
source .venv/bin/activate
# Windows development machine:
# .venv\Scripts\activate
```

### 4. Install dependencies

Review `requirements.txt` and install only the packages compatible with your Raspberry Pi OS, camera stack, and model runtime:

```bash
pip install -r requirements.txt
```

YOLO model weights are not included. Add your own permitted model file and update the model path in `config/config.example.yaml`.

### 5. Configure the system

Copy `config/config.example.yaml` to a local configuration file, then enter the actual camera, model, GPS, telemetry, and flight-control settings. Do not commit credentials, private network details, or device secrets.

### 6. Run

The included `src/main.py` is a safe integration scaffold. Hardware adapters are intentionally placeholders until the exact device models and interfaces are configured. Do not connect it to a live aircraft or arm motors based on this scaffold alone.

```bash
python -m src.main
```

## Safety

- Test perception and navigation logic in recorded-data playback or a suitable simulator first.
- Keep propellers removed during bench testing of electronics and software.
- Use a controlled test area, an appropriate safety observer, and a manual override.
- Configure geofencing, failsafe behavior, return/land behavior, and loss-of-link handling in the actual flight-control system.
- Never treat camera-based obstacle detection as a guaranteed collision-avoidance safety system.
- Automatic charging must use a properly rated charging circuit, battery-management protections, electrical isolation as appropriate, and verified dock alignment.
- Follow local UAV rules and permissions.

See [`docs/operation_and_safety.md`](docs/operation_and_safety.md).

## Testing and evidence

The project owner reports that the project is fully tested. Add the actual test date, environment, test cases, measured results, and photos/videos to [`docs/testing.md`](docs/testing.md) so others can reproduce and verify the results.

## Future improvements

- Documented hardware-in-the-loop testing
- Flight log analysis and telemetry dashboards
- Model optimization for Raspberry Pi inference
- Redundant sensing and robust failsafe strategies
- Reproducible docking and charging validation
- Automated regression tests using recorded flight data

## License

Choose and add a license before accepting external contributions. Until then, all rights remain with the project owner.
