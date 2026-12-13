import random
import time

print("heartbeat iot system")

while True:
    heartbeat=random.randint(0,150)
    print("heartbeat:",heartbeat,"BPM")

    if heartbeat>72:
        print("serious matter")

    else:
        print("all is well")


    time.sleep(10)
