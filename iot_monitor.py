"""IoT telemetry interface placeholder."""
class IoTMonitor:
    def publish_status(self, status: dict) -> None:
        """Publish sanitized UAV status using the configured IoT transport."""
        raise NotImplementedError("Configure the actual broker/protocol and credentials.")
