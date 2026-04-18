"""Strategy for creatures with HealCapability: attack then heal."""
from ex0.Creature import Creature
from ex1.HealCapability import HealCapability
from ex2.BattleStrategy import BattleStrategy
from ex2.InvalidStrategyError import InvalidStrategyError


class DefensiveStrategy(BattleStrategy):
    """
    Strategy for healing-capable creatures.

    Sequence: attack → heal.
    Only valid for creatures that implement HealCapability.
    """

    def is_valid(self, creature: Creature) -> bool:
        """
        Return True only if the creature has HealCapability.

        Parameters
        ----------
        creature : Creature
            The creature to validate.

        Returns
        -------
        bool
            True if the creature is an instance of HealCapability.
        """
        return isinstance(creature, HealCapability)

    def act(self, creature: Creature) -> None:
        """
        Execute attack → heal sequence.

        Parameters
        ----------
        creature : Creature
            The creature performing the sequence.

        Raises
        ------
        InvalidStrategyError
            If the creature does not have HealCapability.
        """
        if not self.is_valid(creature):
            msg = (
                f"Invalid Creature '{creature.name}'"
                " for this defensive strategy"
            )
            raise InvalidStrategyError(msg)

        heal_creature: HealCapability = creature  # type: ignore
        print(creature.attack())
        print(heal_creature.heal())
