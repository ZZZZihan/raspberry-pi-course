import socket
HOST ='0.0.0.0'
PORT =5000
s=socket.socket()
s.bind((HOST,PORT))
s.listen(1)

print("waiting")

while True:
  conn,addr = s.accept()
  data=conn.recv(65536).decode(errors='ignore')

  with open("clip.txt","w",encoding="utf-8") as f:
    f.write(data)

  print("Received:",data[:50])
  conn.close()
