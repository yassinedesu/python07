"""Concrete Aqua-family base creature."""
from ex0.Creature import Creature


class Aquabub(Creature):
    """Base creature of the Aqua family."""

    def __init__(self) -> None:
        """Initialise Aquabub with fixed name and type."""
        super().__init__("Aquabub", "Water")

    def attack(self) -> str:
        """
        Return Aquabub's attack message.

        Returns
        -------
        str
            The attack string for Aquabub.
        """
        return "Aquabub uses Water Gun!"
