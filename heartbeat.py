import random
import time

print("AAJ APUN TERA DIL KHOLEGA")

while True:

    heartbeat = random.randint(0, 150)

    print("heartbeat per second ::", heartbeat, "BPM")

    if heartbeat == 0:
        print("khel khatam!!")

    elif heartbeat < 50:
        print("dip-ration liike kaushal!!")

    elif heartbeat > 49:
        print("thode sadme hai par koi na !!")

    elif heartbeat > 90:
        print("bhut dekh liya kya?")

    else:
        print("tum jinda kahe ho be !!")

    
    time.sleep(5)