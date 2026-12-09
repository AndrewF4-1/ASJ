import socket
import threading
class ASJ_Host_Server: #Automatically Scanning Jobs

    def __init__(self, port):
        if not (0<port<65335):
            raise ValueError("Port must be between 1 and 65534")
        self.port = port

        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.cliet_sockets = []
        self.clients_lock = threading.Lock()


    def set_up_server(self):
        print(f'Setting up server...')
        self.server_socket.bind(('0.0.0.0',self.port))
        self.server_socket.listen()
        print(f'Server is ready! on port{self.port}')

if __name__ == '__main__':#"run this code only when this file is started directly, not when another file imports it"
    server = ASJ_Host_Server(6666)
    server.set_up_server()