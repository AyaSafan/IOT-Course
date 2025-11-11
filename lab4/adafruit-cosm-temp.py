import time
import RPi.GPIO as GPIO

# Import SPI library (for hardware SPI) and MCP3008 library.
# import Adafruit_GPIO.SPI as SPI
import Adafruit_MCP3008


# Software SPI configuration:
CLK  = 18
MISO = 23
MOSI = 24
CS   = 25
mcp = Adafruit_MCP3008.MCP3008(clk=CLK, cs=CS, miso=MISO, mosi=MOSI)

# Hardware SPI configuration:
# SPI_PORT   = 0
# SPI_DEVICE = 0
# mcp = Adafruit_MCP3008.MCP3008(spi=SPI.SpiDev(SPI_PORT, SPI_DEVICE))

# temperature sensor connected channel 0 of mcp3008
adcnum = 0

         
try:
        print("will start detec water level\n")
        while True:
                # read the analog pin (temperature sensor LM35)
                adc_value= mcp.read_adc(adcnum)

                # convert analog reading to millivolts = ADC * ( 3300 / 1024 )

                # adc_value does not actually return the output voltage of the sensor. 
                # Instead it maps the input voltage between 0 and the ADC reference voltage 
                # (technically it is the operating voltage i.e. 5V or 3.3V unless you change it) 
                # to 10-bit integer values ​​ranging from 0 to 1023. 
                # To convert this value back to the sensor’s output voltage, use this formula:
                millivolts = adc_value * ( 3300.0 / 1024.0)

                # 10 mv per degree 
                temp_C = ((millivolts - 100.0) / 10.0) - 40.0

                # convert celsius to fahrenheit 
                temp_F = ( temp_C * 9.0 / 5.0 ) + 32

                # remove decimal point from millivolts
                millivolts = "%d" % millivolts

                # show only one decimal place for temprature and voltage readings
                temp_C = "%.1f" % temp_C
                temp_F = "%.1f" % temp_F

                print("Celsius temp: " + temp_C)
                print("Fahrenheit temp: " + temp_F)

                time.sleep(1)
        
finally:
        GPIO.cleanup()



