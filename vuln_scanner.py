import socket

# Initialize the base score
score = 100

# Function to perform a basic port scan
def port_scan(target, ports):
    global score
    print(f"\n[+] Scanning Target: {target}")
    print("[+] Scanning Ports: ", ports)

    # Translate hostname to IPv4
    ip = socket.gethostbyname(target)
    
    for port in ports:
        try:
            # Create a socket object
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            socket.setdefaulttimeout(1)  # 1 second timeout
            
            # Attempt to connect to the target port
            result = sock.connect_ex((ip, port))
            
            # Check if the port is open
            if result == 0:
                print(f"[+] Port {port} is open.")
                banner_grab(ip, port)  # Perform banner grabbing if the port is open
                score -= 5  # Deduct points for each open port
            sock.close()
        except Exception as e:
            print(f"[-] Error scanning port {port}: {e}")

# Function to grab banners from open ports
def banner_grab(ip, port):
    global score
    try:
        print(f"[+] Attempting Banner Grabbing on {ip}:{port}")
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((ip, port))
        s.send(b'HEAD / HTTP/1.1\r\n\r\n')  # Send a simple HTTP request
        banner = s.recv(1024).decode().strip()
        print(f"[+] Banner for {ip}:{port}: {banner}")

        # Simple check for outdated software or vulnerable banners
        if "Server: Apache/2.2" in banner or "nginx/1.12" in banner:
            print("[-] Outdated server software detected!")
            score -= 10  # Deduct points for outdated server software
        s.close()
    except Exception as e:
        print(f"[-] Failed to grab banner on {ip}:{port}: {e}")

# Main function
if __name__ == "__main__":
    target = input("[*] Enter target to scan (e.g., example.com): ")
    ports_to_scan = [21, 22, 23, 80, 443, 8080]  # Common ports to scan
    port_scan(target, ports_to_scan)
    
    # Display the final security score
    print(f"\n[+] Final Security Score for {target}: {max(0, score)} / 100")
