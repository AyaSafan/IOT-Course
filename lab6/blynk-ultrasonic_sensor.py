import time
import requests

import RPi.GPIO as GPIO

TRIG = 3
ECHO = 5

GPIO.setmode(GPIO.BOARD)
GPIO.setup(TRIG ,GPIO.OUT)
GPIO.setup(ECHO,GPIO.IN)
GPIO.setup(7 ,GPIO.OUT, initial=GPIO.LOW)

GPIO.output(TRIG, False)

token="BLYNK_AUTH_TOKEN"

def writeVirtualPin(token,pin,value):
	api_url = "https://blynk.cloud/external/api/update?token="+token+"&"+pin+"="+value
	response = requests.get(api_url)
	if "200" in str(response):
		print("Value successfully updated")
	else:
		print("Could not find the device token or wrong pin format")
   

print("Starting.....")
time.sleep(2)

try:
   while True:
      GPIO.output(TRIG, True)
      time.sleep(0.00001)
      GPIO.output(TRIG, False)
      
      while GPIO.input(ECHO)==0:
         pulse_start = time.time()

      while GPIO.input(ECHO)==1:
         pulse_stop = time.time()

      pulse_time = pulse_stop - pulse_start

      distance = pulse_time * 17150
      rounded_distance = round(distance, 2)
      print(rounded_distance);
      writeVirtualPin(token,"v5", str(rounded_distance))

      time.sleep(1)
      
finally:
   GPIO.cleanup() # this ensures a clean exit  