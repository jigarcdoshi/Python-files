import socket
import pprint
s = socket.socket()

host = socket.gethostname()
port = 8000
s.bind((host,port))

s.listen(5)
while True:
  c, addr = s.accept()
  print(f'Got connection from {addr}')
  addrinfo1 = socket.getaddrinfo(None,8080)
  print(addrinfo1)
  # pprint(addrinfo1)
  c.send('Thank you for connecting'.encode())
  c.close()

