"""Concrete evolved Grass-family creature with healing capability."""
from ex0.Creature import Creature
from ex1.HealCapability import HealCapability


class Bloomelle(Creature, HealCapability):
    """
    Evolved form of the healing Grass family.

    Inherits from both Creature and HealCapability.
    """

    def __init__(self) -> None:
        """Initialise Bloomelle with name and type."""
        Creature.__init__(self, "Bloomelle", "Grass/Fairy")
        HealCapability.__init__(self)

    def attack(self) -> str:
        """
        Return Bloomelle's attack message.

        Returns
        -------
        str
            The attack string for Bloomelle.
        """
        return "Bloomelle uses Petal Dance!"

    def heal(self) -> str:
        """
        Return Bloomelle's heal message.

        Returns
        -------
        str
            A description of the large group heal.
        """
        return "Bloomelle heals itself and others for a large amount"
