"""Concrete base Grass-family creature with healing capability."""
from ex0.Creature import Creature
from ex1.HealCapability import HealCapability


class Sproutling(Creature, HealCapability):
    """
    Base form of the healing Grass family.

    Inherits from both Creature and HealCapability.
    Creature provides describe() and the attack interface.
    HealCapability provides the heal interface.
    """

    def __init__(self) -> None:
        """Initialise Sproutling. Both parent __init__ methods are called."""
        # Creature.__init__ sets name and type
        Creature.__init__(self, "Sproutling", "Grass")
        # HealCapability has no __init__ state, but calling ABC is harmless
        HealCapability.__init__(self)

    def attack(self) -> str:
        """
        Return Sproutling's attack message.

        Returns
        -------
        str
            The attack string for Sproutling.
        """
        return "Sproutling uses Vine Whip!"

    def heal(self) -> str:
        """
        Return Sproutling's heal message.

        Returns
        -------
        str
            A description of the small self-heal.
        """
        return "Sproutling heals itself for a small amount"
