"""Concrete factory producing Aqua-family creatures."""
from ex0.CreatureFactory import CreatureFactory
from ex0.Creature import Creature
from ex0.Aquabub import Aquabub
from ex0.Torragon import Torragon


class AquaFactory(CreatureFactory):
    """Factory that produces Aquabub (base) and Torragon (evolved)."""

    def create_base(self) -> Creature:
        """
        Create the base Aqua creature.

        Returns
        -------
        Creature
            A new Aquabub instance.
        """
        return Aquabub()

    def create_evolved(self) -> Creature:
        """
        Create the evolved Aqua creature.

        Returns
        -------
        Creature
            A new Torragon instance.
        """
        return Torragon()
