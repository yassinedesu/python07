"""
battle.py — Exercise 0 test script.

Tests the abstract factory pattern by using FlameFactory and AquaFactory
to create creatures, describe them, make them attack, and battle each other.
"""
from ex0 import FlameFactory, AquaFactory
from ex0.CreatureFactory import CreatureFactory
from ex0.Creature import Creature


def test_factory(factory: CreatureFactory) -> None:
    """
    Test that a factory can create both forms and that each can act.

    Parameters
    ----------
    factory : CreatureFactory
        Any concrete factory that implements the CreatureFactory interface.
    """
    print("Testing factory")

    # Create both forms through the factory interface only
    base: Creature = factory.create_base()
    evolved: Creature = factory.create_evolved()

    # Each creature must be describable and able to attack
    print(base.describe())
    print(base.attack())
    print(evolved.describe())
    print(evolved.attack())


def test_battle(
        factory_a: CreatureFactory, factory_b: CreatureFactory
        ) -> None:
    """
    Make the base creatures from two factories fight each other.

    Parameters
    ----------
    factory_a : CreatureFactory
        The first creature's factory.
    factory_b : CreatureFactory
        The second creature's factory.
    """
    print("Testing battle")

    creature_a: Creature = factory_a.create_base()
    creature_b: Creature = factory_b.create_base()

    # Show both combatants
    print(creature_a.describe())
    print(" vs.")
    print(creature_b.describe())
    print(" fight!")

    # Both attack
    print(creature_a.attack())
    print(creature_b.attack())


if __name__ == "__main__":
    flame_factory: FlameFactory = FlameFactory()
    aqua_factory: AquaFactory = AquaFactory()

    test_factory(flame_factory)
    print()
    test_factory(aqua_factory)
    print()
    test_battle(flame_factory, aqua_factory)
