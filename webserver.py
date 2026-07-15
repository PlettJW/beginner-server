import socket
import sys
import threading

import datetime
import os
import time
import pytz


HOST = ''               # Symbolic name meaning all available interfaces
PORT = int(sys.argv[1])      # port recieved from arg line
FILE = str(sys.argv[2])      # file revieved from arg line
FILE = FILE.replace('/', '')
multiThread = False     # deflaut multithread to false

#http stuff----------------------------------------------------------------------------------

head = """HTTP/1.1 200 OK
Content-Length: {}
Content-Type: {}
Last-Modified: {}
Server: shadow_garden
"""


badRequest = """HTTP/1.1 400 Bad Request
Server: shadow_garden
"""

notFound = """HTTP/1.1 404 Not Found
Server: shadow_garden
"""
#webserver code that does the work ------------------------------------------------------------------------------

#check if command line argument to inable multithread is present 
if len(sys.argv) == 4:
    if str(sys.argv[3]) == '-m':
        multiThread = True

#signal the start of the server and if its multithread or not
print('running server, shareing: ' + FILE +' on port: ' + str(PORT) +'  multithread: ' + str(multiThread))

#this is a mess but its my first time in python so... idk
def handleThread(conn:socket, num:int):
    with conn:
        #print('Connected by', addr)
        
        data = conn.recv(1024)
        data = data.decode("utf-8")
        
        #parse the request
        data = data.split(' ')  
        
        #attempt a look up
        response = '' #used to keep track of if an error has occured 
        content = '' #used to store the content 
        try:
            #what is the content type-----------------------------
            lookup = data[1]
            contentType = lookup.split('.')
            contentType = contentType[1]
            
            if contentType == 'png' or contentType == 'jpeg' or contentType == 'ico':
                contentType = 'image/' + contentType            
            elif contentType == 'html' or contentType == 'js':
                contentType = 'text/' + contentType
            elif contentType == 'jar':
                contentType = 'application/java-archive'
            elif contentType == 'json':
                contentType = 'application/' + contentType
            else:
                response = badRequest
                
            #find the content---------------------------------- 
            if response == '':
                try:
                    f = open(FILE + lookup,'rb')
                    content = f.read()
                except Exception as e:
                    response = notFound
            
            #caused errors so commented out 
            
            if response == '':        
                lastUpdatedPattern = "%a, %d %b %Y %H:%M:%S %Z"
                modifiedTimestamp = os.path.getmtime(FILE + lookup)
                # hardcoding Winnipeg for simplicity
                modifiedTime = datetime.datetime.fromtimestamp(modifiedTimestamp, tz=pytz.timezone("America/Winnipeg"))
                forHeader = modifiedTime.strftime(lastUpdatedPattern)
            
            #find request type
            if response == '':
                if data[0] == 'GET':
                    response = head.format(len(content), contentType, forHeader) + "\n"
                    conn.sendall(response.encode())
                    conn.sendall(content)
                
                elif data[0] == 'HEAD':
                    response = head.format(len(content), contentType, forHeader)
                    conn.sendall(response.encode())
                else:
                    response = badRequest
                    
            
        except Exception as e:
            response = badRequest
        if response == badRequest or response == notFound:
            conn.sendall(response.encode())

#actual webserver --------------------------------------------------------------------------------------------
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen(1)
    while True:
        try:
            conn, addr = s.accept()
            hitCounts = 0
            #multithreading
            if multiThread == True:
                hitCounts += 1
                theThread = threading.Thread(target=handleThread, args=(conn,hitCounts))
                #theThread = threading.Thread(target=handleThread, args=tuple(conn))
                theThread.start()
                #print("Running {} threads".format(threading.active_count()))
            else:
                handleThread(conn, hitCounts)
        except KeyboardInterrupt as ki:
            print("Buh bye")
            sys.exit()
        except Exception as e:
            print(e)
            print("whoops")
