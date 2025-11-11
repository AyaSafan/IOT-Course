# code explanation: http://www.iocare.in/post/ultrasound-sensing-python
import time

import RPi.GPIO as GPIO


GPIO.setmode(GPIO.BOARD)

TRIG = 3
ECHO = 5


GPIO.setup(TRIG ,GPIO.OUT)
GPIO.setup(ECHO,GPIO.IN)
GPIO.setup(7 ,GPIO.OUT, initial=GPIO.LOW)

GPIO.output(TRIG, False)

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

      time.sleep(1)
      
      if distance < 4:
         print("Too close!")
         GPIO.output(7, True);
         time.sleep(0.5)
         GPIO.output(7, True);
         time.sleep(0.5)
         GPIO.output(7, True);
         time.sleep(0.5)
         GPIO.output(7, True);
         time.sleep(0.5)
      else:
         GPIO.output(7, False);
finally:
   GPIO.cleanup() # this ensures a clean exit  