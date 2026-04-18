"""Concrete base Normal-family creature with transform capability."""
from ex0.Creature import Creature
from ex1.TransformCapability import TransformCapability


class Shiftling(Creature, TransformCapability):
    """
    Base form of the transforming Normal family.

    When transformed, the attack method returns a powered-up message.
    """

    def __init__(self) -> None:
        """Initialise Shiftling. TransformCapability sets is_transformed."""
        Creature.__init__(self, "Shiftling", "Normal")
        # TransformCapability.__init__ sets self.is_transformed = False
        TransformCapability.__init__(self)

    def attack(self) -> str:
        """
        Return the attack message, which changes when transformed.

        Returns
        -------
        str
            Normal attack when not transformed,
            boosted attack when transformed.
        """
        if self.is_transformed:
            return "Shiftling performs a boosted strike!"
        return "Shiftling attacks normally."

    def transform(self) -> str:
        """
        Set transformed state to True and return the transformation message.

        Returns
        -------
        str
            A description of shifting into a sharper form.
        """
        self.is_transformed = True
        return "Shiftling shifts into a sharper form!"

    def revert(self) -> str:
        """
        Set transformed state to False and return the reversion message.

        Returns
        -------
        str
            A description of returning to normal.
        """
        self.is_transformed = False
        return "Shiftling returns to normal."
