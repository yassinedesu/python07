"""Concrete Flame-family evolved creature."""
from ex0.Creature import Creature


class Pyrodon(Creature):
    """Evolved creature of the Flame family."""

    def __init__(self) -> None:
        """Initialise Pyrodon with fixed name and type."""
        super().__init__("Pyrodon", "Fire/Flying")

    def attack(self) -> str:
        """
        Return Pyrodon's attack message.

        Returns
        -------
        str
            The attack string for Pyrodon.
        """
        return "Pyrodon uses Flamethrower!"
