import platform
import time
from gpio import led, button

def delay(ms: float) -> None:
    """Generate delay.

    Args:
        ms: Duration in ms.
    """
    time.sleep(ms / 1000.0)


def is_rpi() -> bool:
    """Check whether the platform used is a Raspberry Pi.

    Returns:
        True if the platform used is a Raspberry Pi, false otherwise.
    """
    return "raspberrypi" in platform.uname().node.lower()


def main() -> None:
    """
    Blink an LED connected to pin 17 whenever a button connected to pin 27 is pressed.
    """
    rpi     = is_rpi()
    led1    = led.Rpi(17) if rpi else led.Stub(17)
    button1 = button.Rpi(27) if rpi else button.Stub(27)
        
    while True:
        if button1.isPressed():
            led1.toggle()
            delay(100)
        delay(10)


# Invoke the main function if this is the startup script.
if __name__ == "__main__":
   main()