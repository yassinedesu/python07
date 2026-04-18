"""
tournament.py — Exercise 2 test script.

Demonstrates the abstract strategy pattern by running three tournament
scenarios: basic, error-triggering, and multi-opponent.
"""
from typing import List, Tuple

from ex0 import FlameFactory, AquaFactory
from ex0.CreatureFactory import CreatureFactory
from ex0.Creature import Creature
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import NormalStrategy, AggressiveStrategy, DefensiveStrategy
from ex2.BattleStrategy import BattleStrategy
from ex2.InvalidStrategyError import InvalidStrategyError

# Type alias for readability: each opponent is a factory+strategy pair
Opponent = Tuple[CreatureFactory, BattleStrategy]


def battle(opponents: List[Opponent]) -> None:
    """
    Run a round-robin tournament among all opponents.

    Each opponent fights every other opponent exactly once. Each fight
    uses the base creature from each factory paired with its strategy.
    If a strategy-creature combination is invalid, the battle is aborted
    with an error message and the tournament ends.

    Parameters
    ----------
    opponents : List[Opponent]
        A list of (CreatureFactory, BattleStrategy) tuples.
    """
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    # Iterate over all unique pairs — each pair fights once
    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            factory_a, strategy_a = opponents[i]
            factory_b, strategy_b = opponents[j]

            # Each fight uses a fresh base creature from each factory
            creature_a: Creature = factory_a.create_base()
            creature_b: Creature = factory_b.create_base()

            print("\n* Battle *")
            print(creature_a.describe())
            print(" vs.")
            print(creature_b.describe())
            print(" now fight!")

            try:
                # Each creature fights using its own assigned strategy
                strategy_a.act(creature_a)
                strategy_b.act(creature_b)
            except InvalidStrategyError as error:
                # The tournament is aborted on the first invalid combination
                print(f"Battle error, aborting tournament: {error}")
                return


if __name__ == "__main__":
    """Instantiate all factories"""
    flame_factory: FlameFactory = FlameFactory()
    aqua_factory: AquaFactory = AquaFactory()
    healing_factory: HealingCreatureFactory = HealingCreatureFactory()
    transform_factory: TransformCreatureFactory = TransformCreatureFactory()

    """Instantiate all strategies"""
    normal_strategy: NormalStrategy = NormalStrategy()
    aggressive_strategy: AggressiveStrategy = AggressiveStrategy()
    defensive_strategy: DefensiveStrategy = DefensiveStrategy()

    """Tournament 0: basic — valid combinations"""
    print("Tournament 0 (basic)")
    print(" [ (Flameling+Normal), (Healing+Defensive) ]")
    battle([
        (flame_factory, normal_strategy),
        (healing_factory, defensive_strategy),
    ])

    print()

    """Tournament 1: error — Flameling cannot use AggressiveStrategy"""
    print("Tournament 1 (error)")
    print(" [ (Flameling+Aggressive), (Healing+Defensive) ]")
    battle([
        (flame_factory, aggressive_strategy),
        (healing_factory, defensive_strategy),
    ])

    print()

    """Tournament 2: multiple opponents — all valid combinations"""
    print("Tournament 2 (multiple)")
    print(" [ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    battle([
        (aqua_factory, normal_strategy),
        (healing_factory, defensive_strategy),
        (transform_factory, aggressive_strategy),
    ])
