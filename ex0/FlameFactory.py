"""Concrete factory producing Flame-family creatures."""
from ex0.CreatureFactory import CreatureFactory
from ex0.Creature import Creature
from ex0.Flameling import Flameling
from ex0.Pyrodon import Pyrodon


class FlameFactory(CreatureFactory):
    """Factory that produces Flameling (base) and Pyrodon (evolved)."""

    def create_base(self) -> Creature:
        """
        Create the base Flame creature.

        Returns
        -------
        Creature
            A new Flameling instance.
        """
        return Flameling()

    def create_evolved(self) -> Creature:
        """
        Create the evolved Flame creature.

        Returns
        -------
        Creature
            A new Pyrodon instance.
        """
        return Pyrodon()
