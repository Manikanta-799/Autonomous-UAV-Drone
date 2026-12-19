# Operation and Safety

This project involves a flying robot and battery-powered charging hardware. This document is not a substitute for the aircraft manufacturer's instructions, local aviation requirements, or a formal safety assessment.

## Before testing
- Inspect frame, propellers, motors, wiring, fasteners, and battery condition.
- Confirm GPS quality, sensor health, camera operation, and telemetry link.
- Verify manual override and configured failsafe actions.
- Set an appropriate geofence and test area.
- Keep people and property clear of the operating area.
- Conduct bench tests with propellers removed.

## Autonomous operation
- Validate navigation and obstacle logic in simulation or recorded-data replay first.
- Use a qualified observer and maintain a safe means of taking manual control.
- Do not rely on a single camera or detector as the only collision-avoidance mechanism.
- Stop the test if localization, telemetry, or sensor data becomes unreliable.

## Landing and charging
- Verify the landing marker and camera calibration.
- Confirm dock alignment and physical stability before enabling charging.
- Use a charger and battery-management system rated for the battery chemistry and pack configuration.
- Implement independent over-current, over-voltage, over-temperature, and emergency-isolation protections as appropriate.
- Never allow software-only marker detection to bypass electrical safety interlocks.

## Compliance
Operate only where permitted and comply with applicable local UAV rules, registration, airspace, and privacy requirements.
