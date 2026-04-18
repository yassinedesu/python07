"""
Package ex2: Abstract Strategy.

Exposes strategy classes. The tournament script imports from here.
"""
from ex2.BattleStrategy import BattleStrategy
from ex2.NormalStrategy import NormalStrategy
from ex2.AggressiveStrategy import AggressiveStrategy
from ex2.DefensiveStrategy import DefensiveStrategy

__all__ = [
    "BattleStrategy",
    "NormalStrategy",
    "AggressiveStrategy",
    "DefensiveStrategy",
]
