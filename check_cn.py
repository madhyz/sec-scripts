import ssl
import socket
import sys
import ipaddress

PORT = 443

def get_cn(values: dict):
        for lines in values["subject"]:
            if lines[0][0] == "commonName":
                return lines[0][1]
        return None

# create SSL context
context = ssl.create_default_context()

# deactivate hostname check
context.check_hostname = False

while True:
    DST_IP = input(f"Enter the destination IP (type q to exit): ")
    if not DST_IP:
        print("IP cannot be empty.")
        continue
    if DST_IP.lower() == 'q':
        sys.exit(0)
    try:
        ipaddress.ip_address(DST_IP)
    except ValueError:
        print("Invalid IP address")
        continue

    # open & wrap socket + get certificate
    try:
        with socket.create_connection((DST_IP, PORT), timeout=5) as sock:
            with context.wrap_socket(sock) as wrapped_sock:
                cert = wrapped_sock.getpeercert()
                print(f"CN for {DST_IP} is: {get_cn(cert)}")
    except Exception as e:
        print(f"Failed with the following error: {e}")
