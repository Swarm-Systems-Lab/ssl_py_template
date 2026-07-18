"""High-level controller -- writes the reference command the low-level controller tracks."""

__all__ = ["ExampleControllerHL"]

import numpy as np
from ssl_simulator import System


class ExampleControllerHL(System):
    """Write a rotating reference into the ``cmd`` component.

    Time-driven: it reads no component, only ``world.time``. Because the low-level controller
    *reads* ``cmd`` and this one *writes* it, the scheduler runs this system first -- layering is
    expressed purely through the declared reads/writes, with no explicit wiring.

    ``params`` are static run metadata; they land in the log's settings header.
    """

    reads = ()
    writes = ("cmd",)

    def __init__(self, omega=np.pi / 10):
        self.omega = float(omega)
        self.params = {"omega": self.omega}

    def run(self, world, dt):
        angle = world.time * self.omega
        # Vectorized over all N agents: one row broadcast to (N, 2).
        world["cmd"][:] = np.array([np.cos(angle), np.sin(angle)])
