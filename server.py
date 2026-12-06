import socket

DEFAULT_SERVER_PORT = 65431
online_servers = set()

def package_servers():
    lb = b""
    for s in online_servers:
        lb += s.encode() + b":"

    return lb

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:

    # Allow immediate reuse of the port after stopping the server (prevents "Address already in use" errors)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    # Bind the socket to the host and port
    server_socket.bind(("0.0.0.0", DEFAULT_SERVER_PORT))

    # Enable the server to accept connections
    server_socket.listen()
    print(f"Server is listening on {"0.0.0.0"}:{DEFAULT_SERVER_PORT}...")


    while True:
        # Wait for an incoming user connection
        conn, addr = server_socket.accept()

            # set connection recv timeout 1 second

        with conn:
            # loop infinitely to talk as much as we need
            while True:
                # pull all sent data from the socket
                data = b""
                pull = conn.recv(4)
                if len(pull) == 4:
                    length = int.from_bytes(pull, 'little')
                    data = conn.recv(length)

                if data == b"":
                    break

                print(data)

                if data == b"1*":
                    online_servers.add(addr[0])
                    print("Adding ", addr[0])
                elif data == b"0*":
                    online_servers.remove(addr[0])
                    print("Removing ", addr[0])

                p = package_servers()
                conn.sendall(len(p).to_bytes(4, 'little'))
                conn.sendall(p)
