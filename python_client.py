import socket
import threading

request = """GET /images/binary.jpeg
"""

#numtests = 1
testDur = 100 #how long the test will be aka how many requests
#program start time
def makeReq(threadnum:int):
    try:
        
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # now connect to the web server on 
        s.connect(("osprey.cs.umanitoba.ca", 8000))

        s.sendall(request.encode())
        data = s.recv(76480)


        s.close()
        #print each threads end time, the last time printed is the final time
        
    except Exception as e:
        print("", end="")

    
x = testDur  
while x >= 0:
    x-=1
    theThread = threading.Thread(target=makeReq, args=(x,))
        
    theThread.start()

#new testing method
#need to run this 1000 times for actual results 

