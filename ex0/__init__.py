"""
Package ex0: Creature Factory.

Exposes only the abstract factory interface and the two concrete factories.
Concrete Creature classes are intentionally hidden from outside consumers.
"""
from ex0.CreatureFactory import CreatureFactory
from ex0.FlameFactory import FlameFactory
from ex0.AquaFactory import AquaFactory

__all__ = ["CreatureFactory", "FlameFactory", "AquaFactory"]
