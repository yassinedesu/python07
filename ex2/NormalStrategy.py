"""Strategy that works for any creature: simply call attack."""
from ex0.Creature import Creature
from ex2.BattleStrategy import BattleStrategy


class NormalStrategy(BattleStrategy):
    """Universal strategy: the creature just attacks once."""

    def is_valid(self, creature: Creature) -> bool:
        """
        Any creature is valid for the normal strategy.

        Parameters
        ----------
        creature : Creature
            The creature to validate.

        Returns
        -------
        bool
            Always True.
        """
        return True

    def act(self, creature: Creature) -> None:
        """
        Execute a normal attack.

        Parameters
        ----------
        creature : Creature
            The creature performing the attack.
        """
        # NormalStrategy is always valid, so no exception check needed
        print(creature.attack())
