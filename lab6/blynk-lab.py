# Author: peppe8o
# Blog: https://peppe8o.com
# Date: Sep 17th, 2022
# Version: 1.0

# Python3 script to interface basic Blynk rest API with Raspberry PI

import requests

token="ZR0s3laBv8Jf7yp8RlZ8koPr0SmtStRV"

def write(token,pin,value):
	api_url = "https://blynk.cloud/external/api/update?token="+token+"&"+pin+"="+value
	response = requests.get(api_url)
	if "200" in str(response):
		print("Value successfully updated")
	else:
		print("Could not find the device token or wrong pin format")

def read(token,pin):
	api_url = "https://blynk.cloud/external/api/get?token="+token+"&"+pin
	response = requests.get(api_url)
	return response.content.decode()

# Example: write the virtual PIN v5 to set it to 100:
write(token,"v5","150")

# Example: read a virtual PIN and print it on shell
button=read(token,"v1")
print(button)
