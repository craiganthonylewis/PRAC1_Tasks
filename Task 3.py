import socket
import ssl
import threading
import time

HOST = '127.0.0.1'
PORT = 8443


def tls_server():
    """Runs a TLS server using our generated certificate."""
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(certfile="server_cert.pem", keyfile="server_key.pem")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM, 0) as sock:
        sock.bind((HOST, PORT))
        sock.listen(5)
        with context.wrap_socket(sock, server_side=True) as ssock:
            print("[SERVER] Listening for secure connections...")
            while True:
                try:
                    conn, addr = ssock.accept()
                    print(f"[SERVER] Accepted connection from {addr}")
                    data = conn.recv(1024)
                    if data:
                        print(f"[SERVER] Received: {data.decode()}")
                        conn.sendall(b"Hello from TLS Server!")
                    conn.close()
                except ssl.SSLError as e:
                    print(f"[SERVER] SSL Error during handshake: {e}")


def tls_client_success():
    """Simulates a client that TRUSTS our Model CA."""
    time.sleep(1)  # Give server a second to start
    print("\n--- INITIATING SUCCESSFUL TLS CONNECTION ---")
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    context.load_verify_locations(cafile="ca_cert.pem")  # Trust the CA

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM, 0) as sock:
        with context.wrap_socket(sock, server_hostname="localhost") as ssock:
            ssock.connect((HOST, PORT))
            print(f"[CLIENT] Handshake successful!")
            print(f"[CLIENT] Negotiated Cipher: {ssock.cipher()[0]}")
            print(f"[CLIENT] TLS Version: {ssock.cipher()[1]}")
            ssock.sendall(b"Hello Server, I trust you.")
            print(f"[CLIENT] Response: {ssock.recv(1024).decode()}")


def tls_client_failure():
    """Simulates a client that DOES NOT trust our Model CA."""
    time.sleep(1)
    print("\n--- INITIATING FAILURE SCENARIO (Untrusted Cert) ---")
    # Default context relies on system CAs and won't know our custom CA
    context = ssl.create_default_context()

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM, 0) as sock:
            with context.wrap_socket(sock, server_hostname="localhost") as ssock:
                ssock.connect((HOST, PORT))
    except ssl.SSLCertVerificationError as e:
        print(f"[CLIENT FAILURE] Connection rejected by client!")
        print(f"[CLIENT FAILURE] Reason: {e}")


if __name__ == "__main__":
    # Start the server in a background thread
    server_thread = threading.Thread(target=tls_server, daemon=True)
    server_thread.start()

    # Run the success scenario
    tls_client_success()

    # Run the failure scenario required by the rubric
    tls_client_failure()