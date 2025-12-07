import socket

bounce_port = 8250
bounce_host = ''

print(f'PORT {bounce_host.replace(".", ",")},{bounce_port >> 8},{bounce_port & 0xff}')
print()

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(("0.0.0.0", bounce_port))
sock.listen(5)

print(f"Listening on 0.0.0.0:{bounce_port}")
print("Press Ctrl+C to stop")
print()

connection_count = 0

try:
    while True:
        connection_count += 1
        print(f"[{connection_count}] Waiting for connection...")
        
        target_conn, addr = sock.accept()
        print(f"[{connection_count}] Connected from {addr}")

        # Receive all data
        all_data = b''
        target_conn.settimeout(5)
        
        try:
            while True:
                chunk = target_conn.recv(4096)
                if not chunk:
                    break
                all_data += chunk
        except socket.timeout:
            pass
        except Exception as e:
            print(f"[{connection_count}] Error receiving: {e}")

        # Show results
        print(f"[{connection_count}] Received: {len(all_data)} bytes")
        
        if all_data:
            print(f"[{connection_count}] Data:")
            print(all_data.decode('ascii', errors='ignore'))
        
        print()
        
        # Close THIS connection, not the listening socket
        target_conn.close()
        
except KeyboardInterrupt:
    print("\n\nStopped by user")
finally:
    sock.close()
    print("Socket closed")
