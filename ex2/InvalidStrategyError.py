"""Dedicated exception for invalid creature-strategy combinations."""


class InvalidStrategyError(Exception):
    """
    Raised when act() is called with a creature incompatible with the strategy.

    Provides a clear message identifying the creature name and the strategy.
    """
    pass
