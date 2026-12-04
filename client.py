import socket
s = socket.socket()         # Create a socket object
host = socket.gethostname() # Get local machine name
port = 8000                # Reserve a port for your service.
s.connect((host, port))
str = s.recv(1024).decode()
print(str)
s.close                     # Close the socket when done
      