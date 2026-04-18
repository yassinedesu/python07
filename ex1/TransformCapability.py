"""
Module defining the TransformCapability abstract interface.

Independent of the Creature hierarchy. Carries persistent state
(is_transformed) that other methods can check.
"""
from abc import ABC, abstractmethod


class TransformCapability(ABC):
    """Abstract interface for objects that can transform and revert."""

    def __init__(self) -> None:
        """Initialise the transform state to False (not transformed)."""
        # This attribute persists across method calls on the same instance
        self.is_transformed: bool = False

    @abstractmethod
    def transform(self) -> str:
        """
        Activate the transformed state and return a description string.

        Returns
        -------
        str
            A message describing the transformation.
        """
        pass

    @abstractmethod
    def revert(self) -> str:
        """
        Deactivate the transformed state and return a description string.

        Returns
        -------
        str
            A message describing the reversion to normal form.
        """
        pass
