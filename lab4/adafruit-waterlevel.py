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

# sensor signal pin connected to adc #0
signal = 0

         
try:
        print("will start detec water level\n")
        while True:
                adc_value= mcp.read_adc(signal)
                if adc_value == 0:
                        print("no water\n")
                elif adc_value>0 and adc_value<30 :
                        print("it is raindrop\n")
                elif adc_value>=30 and adc_value<200 :
                        print("it is water flow")
                        print("water level:"+str("%.1f"%(adc_value/200.*100))+"%\n")
                time.sleep(1)
        
finally:
        GPIO.cleanup()



