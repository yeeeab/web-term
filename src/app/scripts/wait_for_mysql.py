import os, socket, time

HOST = os.getenv("MYSQL_HOST", "mysql")
PORT = int(os.getenv("MYSQL_PORT", "3306"))
timeout_sec = int(os.getenv("MYSQL_WAIT_TIMEOUT", "90"))
deadline = time.time() + timeout_sec

print(f"[wait_for_mysql] waiting {HOST}:{PORT} up to {timeout_sec}s...")

while time.time() < deadline:
    try:
        with socket.create_connection((HOST, PORT), timeout=2):
            print("[wait_for_mysql] mysql is up!")
            raise SystemExit(0)
    except OSError:
        time.sleep(2)

print("[wait_for_mysql] timed out waiting for mysql")
raise SystemExit(1)
