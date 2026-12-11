import socket
import threading


class ASJ_Host_Server: #Automatically Scanning Jobs

    def __init__(self, port):
        if not (0<port<65535):
            raise ValueError("Port must be between 1 and 65534")
        self.port = port

        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)#the receptionist, only wait for new clients
        self.client_sockets = [] #clipboard to store all the clients that are connected to the server
        self.clients_lock = threading.Lock()#to make sure one thread is not modifying the list of clients while another thread is iterating over it


    def start_socket(self):
        print(f'Setting up server...')
        self.server_socket.bind(('0.0.0.0',self.port))
        self.server_socket.listen()
        print(f'Server is ready! on port{self.port}')

    def accept_clients(self):
        while True:
            conn, addr = self.server_socket.accept()#conn pipe works like a phone line, addr is the address of the client
            with self.clients_lock:
                    self.client_sockets.append(conn)
                    print(f'Client connected from {addr}')
            threading.Thread(target=self.receive_data, args=(conn,addr), daemon=True).start()  
    def receive_data(self, conn, addr):    
        pass
    # def receive_data(self):
        

if __name__ == '__main__':#"run this code only when this file is started directly, not when another file imports it"
    server = ASJ_Host_Server(6666)
    server.set_up_server()