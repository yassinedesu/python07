"""Concrete factory producing transform-capable Normal-family creatures."""
from ex0.CreatureFactory import CreatureFactory
from ex0.Creature import Creature
from ex1.Shiftling import Shiftling
from ex1.Morphagon import Morphagon


class TransformCreatureFactory(CreatureFactory):
    """Factory that produces Shiftling (base) and Morphagon (evolved)."""

    def create_base(self) -> Creature:
        """
        Create the base transforming creature.

        Returns
        -------
        Creature
            A new Shiftling instance.
        """
        return Shiftling()

    def create_evolved(self) -> Creature:
        """
        Create the evolved transforming creature.

        Returns
        -------
        Creature
            A new Morphagon instance.
        """
        return Morphagon()
