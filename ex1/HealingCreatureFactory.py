"""Concrete factory producing healing-capable Grass-family creatures."""
from ex0.CreatureFactory import CreatureFactory
from ex0.Creature import Creature
from ex1.Sproutling import Sproutling
from ex1.Bloomelle import Bloomelle


class HealingCreatureFactory(CreatureFactory):
    """Factory that produces Sproutling (base) and Bloomelle (evolved)."""

    def create_base(self) -> Creature:
        """
        Create the base healing creature.

        Returns
        -------
        Creature
            A new Sproutling instance.
        """
        return Sproutling()

    def create_evolved(self) -> Creature:
        """
        Create the evolved healing creature.

        Returns
        -------
        Creature
            A new Bloomelle instance.
        """
        return Bloomelle()
