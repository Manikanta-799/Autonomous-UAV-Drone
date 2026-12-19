"""Automatic docking/charging interface placeholder."""
class DockingManager:
    def request_docking(self, dock_state: dict) -> bool:
        """Request docking only after independent safety checks pass.

        TODO: Implement hardware-specific alignment, contact detection,
        battery-management protections, charge limits, and emergency isolation.
        """
        raise NotImplementedError("Integrate the validated docking/charging hardware.")
