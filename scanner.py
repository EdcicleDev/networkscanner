import socket
import subprocess
import platform

def get_local_ip():
    hostname = socket.gethostname()
    ip = socket.gethostbyname(hostname)
    return ip

def scan_network(ip_base):
    print(f"scanning: {ip_base}.0/24\n")

    param = "-n" if platform.system().lower() == "windows" else "-c"

    for i in range(1, 255):
        ip = f"{ip_base}.{i}"
        try:
            subprocess.check_output(["ping", param, "1", ip],
                                    stderr=subprocess.DEVNULL)
            print(f"active: {ip}")
        except:
            pass

if __name__ == "__main__":
    local_ip = get_local_ip()
    base = ".".join(local_ip.split(".")[:-1])

    print(f"your IP: {local_ip}")
    scan_network(base)
