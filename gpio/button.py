"""Button driver implementations."""
from abc import ABC, abstractmethod

class Interface(ABC):
    """Button interface."""

    @abstractmethod
    def isPressed(self) -> bool:
        """Check whether the button is pressed.

        Returns:
            True if the button is pressed, false otherwise.
        """
        pass


class Stub(Interface):
    """Button stub."""

    def __init__(self, pin: int) -> None:
        self._pressed = False

    def isPressed(self) -> bool:
        """Check whether the button is pressed.

        Returns:
            True if the button is pressed, false otherwise.
        """
        return self._pressed

    def setPressed(self, pressed: bool) -> None:
        """Simulate button pressdown or release.

        Args:
            pressed: True to indicate pressdown, false to indicate release.
        """
        self._pressed = pressed


class Rpi(Interface):
    """Button driver for Raspberry Pi."""

    def __init__(self, pin: int, active_high: bool = True) -> None:
        import RPi.GPIO as GPIO
        GPIO.setwarnings(False)
        GPIO.setmode(GPIO.BCM)

        self._pin         = pin
        self._active_high = active_high
        GPIO.setup(self._pin, GPIO.IN)

    def __del__(self) -> None:
        GPIO.output(self._pin, 0)
        GPIO.setup(self._pin, GPIO.IN)

    def isPressed(self) -> bool:
        """Check whether the button is pressed.

        Returns:
            True if the button is pressed, false otherwise.
        """
        return GPIO.input(self._pin) == self._active_high
