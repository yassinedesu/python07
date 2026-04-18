"""
Module defining the abstract BattleStrategy interface.

A strategy encapsulates a sequence of actions a creature performs
during a tournament battle. Concrete strategies implement is_valid
(can this creature use this strategy?) and act (execute the sequence).
"""
from abc import ABC, abstractmethod
from ex0.Creature import Creature


class BattleStrategy(ABC):
    """Abstract base class for all battle strategies in DataDeck."""

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        """
        Return True if the creature is compatible with this strategy.

        Parameters
        ----------
        creature : Creature
            The creature to validate against this strategy.

        Returns
        -------
        bool
            True if the strategy can be applied to this creature.
        """
        pass

    @abstractmethod
    def act(self, creature: Creature) -> None:
        """
        Execute this strategy's action sequence for the given creature.

        Must raise InvalidStrategyError if called
         with an incompatible creature.

        Parameters
        ----------
        creature : Creature
            The creature performing the actions.
        """
        pass
