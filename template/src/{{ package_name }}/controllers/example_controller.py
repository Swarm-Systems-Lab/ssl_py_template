"""Low-level controller -- turns the reference command into the robot's velocity command."""

__all__ = ["ExampleController", "example_layered_control"]

from ssl_simulator import System


class ExampleController(System):
    """Scale the reference ``cmd`` into the velocity command ``u``.

    The template for writing your own controller: declare the components you ``reads``/``writes``,
    then mutate them **in place and vectorized** over all N agents inside :meth:`run`. Never loop
    per agent.
    """

    reads = ("cmd",)
    writes = ("u",)

    def __init__(self, kw=1.0):
        self.kw = float(kw)
        self.params = {"kw": self.kw}

    def run(self, world, dt):
        world["u"][:] = self.kw * world["cmd"]


def example_layered_control(world, *, kw=1.0, omega=None):
    """Register the layered-control components and return its systems.

    A *builder* registers the components it owns and hands back the systems to add. Here that is
    the ``cmd`` link between the two controllers.

    Returns ``[high_level, low_level]`` -- but the order you add them does not matter, since the
    scheduler derives it from the declared reads/writes.
    """
    from .example_controller_hl import ExampleControllerHL

    world.add("cmd", dim=2)
    high_level = ExampleControllerHL() if omega is None else ExampleControllerHL(omega=omega)
    return [high_level, ExampleController(kw=kw)]
