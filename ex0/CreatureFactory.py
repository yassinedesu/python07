"""
Module defining the abstract CreatureFactory base class.

A CreatureFactory is the abstract factory interface. Concrete factories
inherit from this and produce a specific family of Creature objects.
"""
from abc import ABC, abstractmethod
from ex0.Creature import Creature


class CreatureFactory(ABC):
    """Abstract factory that creates a family of base and evolved Creatures."""

    @abstractmethod
    def create_base(self) -> Creature:
        """
        Create and return the base-form Creature of this family.

        Returns
        -------
        Creature
            The base-form creature instance.
        """
        pass

    @abstractmethod
    def create_evolved(self) -> Creature:
        """
        Create and return the evolved-form Creature of this family.

        Returns
        -------
        Creature
            The evolved-form creature instance.
        """
        pass
