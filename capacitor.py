"""
capacitor.py — Exercise 1 test script.

Tests healing and transforming creatures by running each through
their full capability sequences.
"""
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex0.CreatureFactory import CreatureFactory
from ex0.Creature import Creature
from ex1.HealCapability import HealCapability
from ex1.TransformCapability import TransformCapability


def test_healing_factory(factory: CreatureFactory) -> None:
    """
    Test a factory that produces healing creatures.

    Creates base and evolved, then runs: describe, attack, heal for each.

    Parameters
    ----------
    factory : CreatureFactory
        A factory whose creatures must implement HealCapability.
    """
    print("Testing Creature with healing capability")

    for label in ("base", "evolved"):
        # Create the appropriate form
        creature: Creature = (
            factory.create_base() if label == "base"
            else factory.create_evolved()
        )

        print(f" {label}:")
        print(creature.describe())
        print(creature.attack())

        # We know this factory produces HealCapability creatures,
        # but we guard the cast defensively
        if isinstance(creature, HealCapability):
            print(creature.heal())


def test_transform_factory(factory: CreatureFactory) -> None:
    """
    Test a factory that produces transforming creatures.

    Creates base and evolved, then runs: describe, attack, transform,
    attack again, revert for each.

    Parameters
    ----------
    factory : CreatureFactory
        A factory whose creatures must implement TransformCapability.
    """
    print("Testing Creature with transform capability")

    for label in ("base", "evolved"):
        creature: Creature = (
            factory.create_base() if label == "base"
            else factory.create_evolved()
        )

        print(f" {label}:")
        print(creature.describe())
        print(creature.attack())

        if isinstance(creature, TransformCapability):
            # Transform, boosted attack, then revert
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())


if __name__ == "__main__":
    healing_factory: HealingCreatureFactory = HealingCreatureFactory()
    transform_factory: TransformCreatureFactory = TransformCreatureFactory()

    test_healing_factory(healing_factory)
    print()
    test_transform_factory(transform_factory)
