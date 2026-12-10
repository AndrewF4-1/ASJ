import socket
import threading
import time

class Client_Server:
    MAX_CONNECT_ATTEMPTS = 5#all upper case due to being fixed parameter
    def __init__(self,port, ip):
        self.port = port #server port
        self.ip = ip # server ip
        
    
    def connect(self):
        for attempt in range(1,self.MAX_CONNECT_ATTEMPTS+1):
            self.socket = socket.socket(socket.AFF_INET, socket.SOCK_STREAM)#client phone to call the server
            try:
                self.socket.connect((self.ip,self.port))
                return 
            except ConnectionRefusedError:
                print(f'Connection attempt {attempt} failed. Retrying...')
                time.sleep(1)

