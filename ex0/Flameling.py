"""Concrete Flame-family base creature."""
from ex0.Creature import Creature


class Flameling(Creature):
    """Base creature of the Flame family."""

    def __init__(self) -> None:
        """Initialise Flameling with fixed name and type."""
        super().__init__("Flameling", "Fire")

    def attack(self) -> str:
        """
        Return Flameling's attack message.

        Returns
        -------
        str
            The attack string for Flameling.
        """
        return "Flameling uses Ember!"
