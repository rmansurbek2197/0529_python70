import socket
import os

def send_file(filename, host, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((host, port))
        print("Connected to the server")
        file_size = os.path.getsize(filename)
        print("File size:", file_size)
        sock.sendall(f"{filename}{sep}{file_size}".encode())
        with open(filename, "rb") as f:
            bytes_sent = 0
            while bytes_sent < file_size:
                chunk = f.read(4096)
                sock.sendall(chunk)
                bytes_sent += len(chunk)
                print(f"Sent {bytes_sent} bytes out of {file_size}")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        sock.close()

def main():
    filename = input("Enter the filename: ")
    host = input("Enter the host: ")
    port = int(input("Enter the port: "))
    sep = "<SEP>"
    send_file(filename, host, port)

if __name__ == "__main__":
    main()

class Server:
    def __init__(self, host, port):
        self.host = host
        self.port = port
        self.sep = "<SEP>"

    def start(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.bind((self.host, self.port))
        sock.listen(1)
        print("Server is listening")
        while True:
            conn, addr = sock.accept()
            print("Connected to the client")
            data = conn.recv(1024).decode()
            filename, file_size = data.split(self.sep)
            file_size = int(file_size)
            with open(filename, "wb") as f:
                bytes_received = 0
                while bytes_received < file_size:
                    chunk = conn.recv(4096)
                    f.write(chunk)
                    bytes_received += len(chunk)
                    print(f"Received {bytes_received} bytes out of {file_size}")
            conn.close()

class Client:
    def __init__(self, host, port):
        self.host = host
        self.port = port
        self.sep = "<SEP>"

    def start(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((self.host, self.port))
        print("Connected to the server")
        filename = input("Enter the filename: ")
        file_size = os.path.getsize(filename)
        sock.sendall(f"{filename}{self.sep}{file_size}".encode())
        with open(filename, "rb") as f:
            bytes_sent = 0
            while bytes_sent < file_size:
                chunk = f.read(4096)
                sock.sendall(chunk)
                bytes_sent += len(chunk)
                print(f"Sent {bytes_sent} bytes out of {file_size}")
        sock.close()

def server_main():
    host = input("Enter the host: ")
    port = int(input("Enter the port: "))
    server = Server(host, port)
    server.start()

def client_main():
    host = input("Enter the host: ")
    port = int(input("Enter the port: "))
    client = Client(host, port)
    client.start()

if __name__ == "__main__":
    while True:
        print("1. Server")
        print("2. Client")
        choice = input("Enter your choice: ")
        if choice == "1":
            server_main()
        elif choice == "2":
            client_main()
        else:
            break