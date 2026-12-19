# Software Setup

## Platform
- Onboard computer: Raspberry Pi
- Language: Python (repository scaffold)
- Computer vision: OpenCV
- Object detection: YOLO implementation used by the project (record exact package/model)
- Configuration: YAML

## Setup
1. Install a supported Raspberry Pi OS image.
2. Update system packages and install the camera dependencies appropriate to the camera module.
3. Clone this repository.
4. Create and activate a Python virtual environment.
5. Review `requirements.txt`; install compatible package versions.
6. Copy `config/config.example.yaml` to a private local config file.
7. Add the model file and configure its path.
8. Configure actual GPS, flight-control, IoT, and docking interfaces.
9. Validate each subsystem independently before integration.

## Reproducibility
Record OS release, Python version, package versions, YOLO model/version, OpenCV version, camera stack, and firmware versions in this file. Raspberry Pi package compatibility varies, so dependency versions should be pinned only after testing on the target board.
