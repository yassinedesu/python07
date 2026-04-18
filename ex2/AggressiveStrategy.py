"""Strategy for creatures with TransformCapability:
transform, attack, revert."""
from ex0.Creature import Creature
from ex1.TransformCapability import TransformCapability
from ex2.BattleStrategy import BattleStrategy
from ex2.InvalidStrategyError import InvalidStrategyError


class AggressiveStrategy(BattleStrategy):
    """
    Strategy for transform-capable creatures.

    Sequence: transform → attack → revert.
    Only valid for creatures that implement TransformCapability.
    """

    def is_valid(self, creature: Creature) -> bool:
        """
        Return True only if the creature has TransformCapability.

        Parameters
        ----------
        creature : Creature
            The creature to validate.

        Returns
        -------
        bool
            True if the creature is an instance of TransformCapability.
        """
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> None:
        """
        Execute transform → attack → revert sequence.

        Parameters
        ----------
        creature : Creature
            The creature performing the sequence.

        Raises
        ------
        InvalidStrategyError
            If the creature does not have TransformCapability.
        """
        if not self.is_valid(creature):
            msg = (
                f"Invalid Creature '{creature.name}'"
                " for this aggressive strategy"
            )
            raise InvalidStrategyError(msg)

        transform_creature: TransformCapability = creature  # type: ignore
        print(transform_creature.transform())
        print(creature.attack())
        print(transform_creature.revert())
