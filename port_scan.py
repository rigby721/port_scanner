#!/usr/bin/evn python3
import socket
from colorama import Fore, init
import sys
init()

def scan(target, ports):
    print("starting scan for "+str(target))
    for port in range(1,ports):
        scan_port(target,port)

def scan_port(ipaddress, port):
    try:
        socket_varable = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket_varable.settimeout(0.5)
        socket_varable.connect((ipaddress, port))
        print("[+] port opened"+str(port))
        socket_varable.close()
    except:
        pass

if len(sys.argv) != 3:
    print(f"{Fore.RED}[-] Usage: python3 port_scan.py <target_ip> <port_range>{Fore.WHITE}")
    sys.exit()

targets = sys.argv[1]
ports = int(sys.argv[2])


if "," in targets:
    print(f"{Fore.GREEN}[*] Scanning multiple targets ")
    for ip in targets.split(","):
        scan(ip.strip(), ports)

else:
    scan(targets, ports)
