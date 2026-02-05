import socket
import threading

ADDR = "127.0.0.1" #localhost
RANGE = 1023
thread_list=[]


def scan(port) -> None:
    
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.1)
    if s.connect_ex((ADDR,port)) == 0:
        print(f"{ADDR}:{port} : open")
    s.close()

for port in range(RANGE+1):
    t = threading.Thread(target=scan, args=(port,))
    thread_list.append(t)
    t.start()

for t in thread_list:
    t.join()

print("done")