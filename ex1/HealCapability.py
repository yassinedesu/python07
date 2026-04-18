"""
Module defining the HealCapability abstract interface.

This class is intentionally independent of the Creature hierarchy.
Any class — not just Creatures — could implement this interface.
"""
from abc import ABC, abstractmethod


class HealCapability(ABC):
    """Abstract interface for objects that can perform a healing action."""

    @abstractmethod
    def heal(self) -> str:
        """
        Perform a heal action and return a description string.

        Returns
        -------
        str
            A message describing the healing action performed.
        """
        pass
