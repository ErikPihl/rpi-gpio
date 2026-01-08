"""LED driver implementations."""
from abc import ABC, abstractmethod

class Interface(ABC):
    """LED interface."""

    @abstractmethod
    def read(self) -> bool:
        """Read input of the LED.

        Returns:
            True if the input is high, false otherwise.
        """
        pass

    @abstractmethod
    def write(self, value: bool) -> None:
        """Write value to the LED.

        Args:
            value: The value to write (true = high, false = low).
        """
        pass

    @abstractmethod
    def toggle(self) -> None:
        """Toggle the LED."""
        pass


class Stub(Interface):
    """LED stub."""

    def __init__(self, pin: int) -> None:
        self._enabled = False

    def read(self) -> bool:
        """Read input of the LED.

        Returns:
            True if the input is high, false otherwise.
        """
        return self._enabled

    def write(self, value: bool) -> None:
        """Write value to the LED.

        Args:
            value: The value to write (true = high, false = low).
        """
        self._enabled = value

    def toggle(self) -> None:
        """Toggle the LED."""
        self._enabled = not self._enabled


class Rpi(Interface):
    """LED driver for Raspberry Pi."""

    def __init__(self, pin: int) -> None:
        import RPi.GPIO as GPIO
        GPIO.setwarnings(False)
        GPIO.setmode(GPIO.BCM)

        self._pin = pin
        GPIO.setup(self._pin, GPIO.OUT)

    def __del__(self) -> None:
        GPIO.output(self._pin, 0)
        GPIO.setup(self._pin, GPIO.IN)

    def read(self) -> bool:
        """Read input of the LED.

        Returns:
            True if the input is high, false otherwise.
        """
        return bool(GPIO.input(self._pin))

    def write(self, value: bool) -> None:
        """Write value to the LED.

        Args:
            value: The value to write (true = high, false = low).
        """
        GPIO.output(self._pin, int(value))

    def toggle(self) -> None:
        """Toggle the LED."""
        value = self.read()
        GPIO.output(self._pin, int(not value))
