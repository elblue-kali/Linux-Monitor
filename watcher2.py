import os
import time

log_path = "/var/log/wtmp"
print("[*] Monitoring Activities Login")

def check_login():
    stream = os.popen('last -n 5')
    output = stream.read()
    print("5 Last Activities")
    print(output)

try:
    while True:
        check_login()
        time.sleep(10)
except KeyboardInterrupt:
    print("[*] Monitoring Complete")
