"""Concrete Aqua-family evolved creature."""
from ex0.Creature import Creature


class Torragon(Creature):
    """Evolved creature of the Aqua family."""

    def __init__(self) -> None:
        """Initialise Torragon with fixed name and type."""
        super().__init__("Torragon", "Water")

    def attack(self) -> str:
        """
        Return Torragon's attack message.

        Returns
        -------
        str
            The attack string for Torragon.
        """
        return "Torragon uses Hydro Pump!"
