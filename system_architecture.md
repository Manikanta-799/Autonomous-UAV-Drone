# System Architecture

## Logical data flow

1. Camera and onboard sensors collect environmental data.
2. Raspberry Pi receives and preprocesses sensor/camera data.
3. YOLO inference identifies configured objects.
4. ArUco detection identifies the landing marker and estimates alignment.
5. Navigation logic combines target, location, and perception inputs.
6. Obstacle-avoidance logic evaluates available sensor observations.
7. A validated flight-control interface executes approved commands.
8. GPS and system telemetry are sent to the IoT monitoring layer.
9. Docking logic coordinates landing and charging only when hardware interlocks permit.

## Interfaces to document
Record the actual interface for every connection: CSI/USB camera, UART/I2C/SPI/GPIO, serial or network flight-control link, GPS transport, IoT protocol, and charging control. Do not infer pin assignments from this conceptual architecture.

## Flight-control boundary
The Raspberry Pi is documented as the main onboard computing controller. If a separate autopilot/flight controller is present, record its model and the command/telemetry protocol. Keep stabilization, arming, failsafe, and motor-control responsibilities explicit.
