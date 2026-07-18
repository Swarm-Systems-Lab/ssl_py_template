"""Example robot model -- a single integrator, ``ṗ = u``."""

__all__ = ["example_robot"]

from ssl_simulator import IntegrationSystem


def example_robot(world, *, p, dim=2):
    """Register the robot's components on ``world`` and return its systems.

    In the ECS core a "robot model" is not an object -- it is a set of component arrays plus the
    rule that advances them. This one is a single integrator, so the command ``u`` *is* the
    derivative of the state ``p`` and no separate dynamics system is needed:

        ``p`` -- integrated state, shape ``(N, dim)``
        ``u`` -- velocity command, written by a controller

    A richer model (e.g. a unicycle) would additionally register a derivative component and a
    dynamics :class:`~ssl_simulator.System` that writes it.

    Returns the systems to hand to ``world.add_system``.
    """
    world.add_state("p", dim=dim, init=p)
    world.add("u", dim=dim)
    return [IntegrationSystem([("p", "u")])]
