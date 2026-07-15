import subprocess
import time


i = 1000
while i >0:
    i-= 1
    start = time.time()
    subprocess.run(['python3','python_client.py'])
    end = time.time()
    print(str(end-start))