import datetime

def log(message):
    time = datetime.datetime.now()
    print(f"[{time}] {message}")
