import socket

class Scanner:
    def __init__(self, ip):
        self.ip = ip
        self.open_ports = []

    def __repr__(self):
        return 'Scanner: {}'.format(self.ip)
   
    def add_port(self, port):
        self.open_ports.append(port)

    def scan(self, lowerport, upperport):
        for port in range(lowerport, upperport + 1):
            if self.is_open(port):
                self.add_port(port)
#This checks the ports to see if they are open and return the output. We are looking for "0", but other codes will explain what happens are are created by the timeout line.
#The timeout line is used due to taking a while to scan each port and waiting for a response. In order to run quickly, if there is no response within .2 seconds, the program
#will move on to the next port.
    def is_open(self, port):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(.2)
        result = s.connect_ex((self.ip, port))
        print("Port {}:    {}".format(port, result))
        s.close()
        return result == 0

    def write(self, filepath):
        with open(filepath, 'w') as f:
            f.write('\n'.join(self.open_ports))

#Range of ports to scan and check if they are open for the local host connection.
def main():
    ip = '127.0.0.1'
    scanner = Scanner(ip)
    scanner.scan(1, 5000)
    print(scanner.open_ports)

if __name__ == '__main__':
    main()