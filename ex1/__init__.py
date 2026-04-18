"""
Package ex1: Capabilities.

Builds on ex0. Exposes only factories. Concrete creatures and capability
classes are internal implementation details.
"""
from ex1.HealingCreatureFactory import HealingCreatureFactory
from ex1.TransformCreatureFactory import TransformCreatureFactory

__all__ = ["HealingCreatureFactory", "TransformCreatureFactory"]
