"""
Module defining the abstract Creature base class.

A Creature has a name and a type string. It can describe itself
(concrete method) and it must know how to attack (abstract method).
"""
from abc import ABC, abstractmethod


class Creature(ABC):
    """Abstract base class for all Creature cards in DataDeck."""

    def __init__(self, name: str, creature_type: str) -> None:
        """
        Initialise a Creature.

        Parameters
        ----------
        name : str
            The display name of the creature (e.g. 'Flameling').
        creature_type : str
            The elemental type string (e.g. 'Fire' or 'Fire/Flying').
        """
        self.name: str = name
        self.creature_type: str = creature_type

    def describe(self) -> str:
        """
        Return a standard description string for the creature.

        Returns
        -------
        str
            A sentence of the form '<name> is a <type> type Creature'.
        """
        return f"{self.name} is a {self.creature_type} type Creature"

    @abstractmethod
    def attack(self) -> str:
        """
        Return the attack string for this creature.

        Subclasses must override this to return their unique attack message.

        Returns
        -------
        str
            The attack message (e.g. 'Flameling uses Ember!').
        """
        pass
