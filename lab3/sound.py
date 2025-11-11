# code explanation: https://www.instructables.com/Sound-Sensor-Raspberry-Pi/

import time
import RPi.GPIO as GPIO


#GPIO SETUP
sound = 8
led = 37
GPIO.setmode(GPIO.BOARD)
GPIO.setup(led ,GPIO.OUT, initial=GPIO.LOW)

# When a GPIO pin is in input mode and not connected to 3.3 volts or ground, the pin is said to be floating, 
# meaning that it has no fixed voltage level. the pin will randomly float between HIGH and LOW
# The pull-up/downs supply that voltage so that the gpio will have a defined value UNTIL an inpuy is supplied.
# You should set a pull-down (to 0) when you expect the input to pull it up to 1.
# You should set a pull-up (to 1) when you expect the input to pull it down to 0.
GPIO.setup(sound, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

try:  
        while True:  
                GPIO.output(led, GPIO.input(sound))  
finally:
        GPIO.cleanup() # this ensures a clean exit  