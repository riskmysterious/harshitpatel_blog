import ssl
import socket

hostname = "www.nykaa.com"
port = 443

context = ssl.create_default_context()

# --- First Connection ---
conn1 = socket.create_connection((hostname, port))
ssl_conn1 = context.wrap_socket(conn1, server_hostname=hostname)

session1 = ssl_conn1.session
print("Session 1 Info:")
print("  Session ID:", session1.id.hex())
print("  Cipher:", ssl_conn1.cipher())
print("  Protocol:", ssl_conn1.version())

ssl_conn1.close()