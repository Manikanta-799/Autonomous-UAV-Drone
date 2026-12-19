"""Entry point for the Autonomous UAV Drone integration scaffold.

This file deliberately does not arm motors or issue flight commands.
Connect and validate hardware-specific adapters before operational use.
"""
from src.perception.yolo_detector import YoloDetector
from src.perception.aruco_landing import ArucoLandingDetector
from src.navigation.navigator import Navigator
from src.navigation.obstacle_avoidance import ObstacleAvoidance
from src.telemetry.gps_tracker import GpsTracker
from src.telemetry.iot_monitor import IoTMonitor
from src.charging.docking_manager import DockingManager


def main() -> None:
    print("Autonomous UAV Drone - integration scaffold")
    print("Controller: Raspberry Pi")
    print("Modules: YOLO, ArUco, navigation, obstacle avoidance, GPS, IoT, docking")
    print("Hardware adapters are placeholders; no flight commands will be sent.")

    # Instantiate modules only after configuring and validating their adapters.
    _modules = (
        YoloDetector(),
        ArucoLandingDetector(),
        Navigator(),
        ObstacleAvoidance(),
        GpsTracker(),
        IoTMonitor(),
        DockingManager(),
    )
    print(f"Loaded {len(_modules)} module interfaces.")


if __name__ == "__main__":
    main()
