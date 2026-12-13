import random
import time
print("IOT temp and humidity monitoring system")
while True:
    temp=random.randint(20,50)
    humidity=random.randint(30,90)
    print("temp:",temp,"C")
    print("humidity:",humidity,"%")

    if temp>35:
        print("Alert:High temp")
    else:
        print("normal temp")


    if humidity>70:
        print("Alert:high humidity") 
    else:
        print("normal humidity")


    time.sleep(10)
