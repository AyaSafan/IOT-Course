# Python3 script to interface Blynk rest API with Raspberry PI 
"""
===================================
Example of turning on and off a LED
from the Blynk 
"""
# Import standard python modules
import time
import requests

# Import Raspberry Pi GPIO library
import RPi.GPIO as GPIO 


# led set up
GPIO.setwarnings(False) # Ignore warning for now
GPIO.setmode(GPIO.BOARD) # Use physical pin numbering
GPIO.setup(8, GPIO.OUT, initial=GPIO.LOW) # Set pin 8 to be an output pin and set initial value to low (off)

# BLYNK_AUTH_TOKEN
token="BLYNK_AUTH_TOKEN"


def readVirtualPin(token,pin):
	api_url = "https://blynk.cloud/external/api/get?token="+token+"&"+pin
	response = requests.get(api_url)
	return response.content.decode()


try:
    while True:
    	#read a Blynk virtual PIN
        data =readVirtualPin(token,"v1")
        if int(data) == 1:
            GPIO.output(8, GPIO.HIGH) # Turn on
            print('received <- ON\n')
        elif int(data) == 0:
            print('received <- OFF\n')
            GPIO.output(8, GPIO.LOW) # Turn off

        # timeout
        time.sleep(0.5)
finally:
    GPIO.cleanup() # this ensures a clean exit  


