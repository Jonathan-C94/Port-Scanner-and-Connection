import socket 

def main():
    #Create a socket connection and add a timeout to avoid long waiting periods.
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.settimeout(100)

    host = '127.0.0.1'
    port = 5000

    try:
        #Sending message to server
        client_socket.connect((host, port))
        print(f"Connected to server at {host}:{port}")
    except socket.error as e:
        print(f"Connection failed: {e}")
        return

    message = "Hello server, this is a test."
    client_socket.sendall(message.encode())
    print("Message sent to server.")

    #Expected response
    try:
        response = client_socket.recv(1024).decode()
        print(f"Server responded: {response}")
    except Exception as e:
        print(f"Failed to receive response: {e}")

    #Close the open connection
    client_socket.close()
    print("Client disconnected.")

if __name__ == '__main__':
    main()
