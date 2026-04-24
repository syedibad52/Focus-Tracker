import time
from datetime import datetime

def start_session():
    mins = int(input("Study minutes: "))
    print("Focus started...")
    
    try:
        time.sleep(mins * 60)
        print("Session completed!")
        log("Completed")
    except KeyboardInterrupt:
        reason = input("\nWhy did you stop? ")
        log(reason)

def log(status):
    with open("log.txt", "a") as f:
        f.write(f"{datetime.now()} - {status}\n")

start_session()
