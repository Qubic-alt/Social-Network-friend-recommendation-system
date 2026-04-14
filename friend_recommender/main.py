import socket
import threading

# Function to receive messages continuously
def receive_messages(sock):
    while True:
        try:
            msg = sock.recv(1024).decode()
            if not msg:
                print("Connection closed by peer.")
                break
            print(f"\nPeer: {msg}")
        except:
            print("Error receiving message.")
            break

# Function to send messages continuously
def send_messages(sock):
    while True:
        msg = input()
        try:
            sock.send(msg.encode())
        except:
            print("Error sending message.")
            break

def start_server():
    host = "0.0.0.0"     # Listen on all network interfaces
    port = 5000          # Any free port

    # Create TCP socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server_socket.bind((host, port))
    server_socket.listen(1)

    print(f"Server started. Waiting for connection on port {port}...")
    conn, addr = server_socket.accept()
    print(f"Connected by {addr}")

    # Start receiver and sender threads
    threading.Thread(target=receive_messages, args=(conn,), daemon=True).start()
    threading.Thread(target=send_messages, args=(conn,), daemon=True).start()

    while True:
        pass  # Keep main thread alive

def start_client():
    server_ip = input("Enter Server IP Address: ").strip()
    port = 5000

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((server_ip, port))
        print("Connected to server!")
    except:
        print("Connection failed.")
        return

    # Start receiver and sender threads
    threading.Thread(target=receive_messages, args=(client_socket,), daemon=True).start()
    threading.Thread(target=send_messages, args=(client_socket,), daemon=True).start()

    while True:
        pass

def main():
    print("Peer-to-Peer Chat Application")
    print("1. Start as Server")
    print("2. Start as Client")
    
    choice = input("Enter choice (1/2): ").strip()

    if choice == "1":
        start_server()
    elif choice == "2":
        start_client()
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()
