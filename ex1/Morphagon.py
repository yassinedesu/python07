"""Concrete evolved Normal/Dragon-family creature with transform capability."""
from ex0.Creature import Creature
from ex1.TransformCapability import TransformCapability


class Morphagon(Creature, TransformCapability):
    """
    Evolved form of the transforming family.

    When transformed, uses a devastating attack.
    """

    def __init__(self) -> None:
        """Initialise Morphagon with name, type, and transform state."""
        Creature.__init__(self, "Morphagon", "Normal/Dragon")
        TransformCapability.__init__(self)

    def attack(self) -> str:
        """
        Return the attack message, boosted when in transformed state.

        Returns
        -------
        str
            Normal or devastating attack message depending on state.
        """
        if self.is_transformed:
            return "Morphagon unleashes a devastating morph strike!"
        return "Morphagon attacks normally."

    def transform(self) -> str:
        """
        Enter dragonic battle form.

        Returns
        -------
        str
            A description of the morph transformation.
        """
        self.is_transformed = True
        return "Morphagon morphs into a dragonic battle form!"

    def revert(self) -> str:
        """
        Return to normal form.

        Returns
        -------
        str
            A description of stabilising form.
        """
        self.is_transformed = False
        return "Morphagon stabilizes its form."
