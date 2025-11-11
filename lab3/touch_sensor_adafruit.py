import time
import RPi.GPIO as GPIO

#sensor pin define
buzzer = 37
touch = 8


#GPIO port init
def init():
    GPIO.setwarnings(False)
    GPIO.setmode(GPIO.BOARD)
    GPIO.setup(buzzer,GPIO.OUT, initial=GPIO.LOW)
    GPIO.setup(touch,GPIO.IN,pull_up_down=GPIO.PUD_UP)
    pass

#turn on buzzer
def buzzer_on():
    print('on');
    GPIO.output(buzzer,GPIO.HIGH)
    pass

#turn off buzzer
def buzzer_off():
    print('off');
    GPIO.output(buzzer,GPIO.LOW)
    pass



touchstatus = False
#read digital touch sensor
def read_touchsensor():
    global touchstatus
    if (GPIO.input(touch)==True):
        touchstatus = not touchstatus
        if touchstatus:
            buzzer_on()   
        else:
            buzzer_off()
        pass
                  

#main loop
def main():
    print("...................................................................System initializing...\n")
    init()
    buzzer_off()
    print("...................................................................Ok \n")
    print("...................................................................Please touch \n")
    while True:
        read_touchsensor()
        time.sleep(0.2)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        pass
    pass
GPIO.cleanup()