import os
import socket
import time


def wait_for_db(host: str, port: int, timeout: int = 60) -> None:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with socket.create_connection((host, port), timeout=2):
                print(f"Banco disponível em {host}:{port}")
                return
        except OSError:
            print(f"Aguardando o PostgreSQL em {host}:{port}...")
            time.sleep(1)
    raise SystemExit(f"Timeout aguardando o PostgreSQL em {host}:{port}")


if __name__ == "__main__":
    db_host = os.getenv("DB_HOST", "db")
    db_port = int(os.getenv("DB_PORT", "5432"))
    wait_for_db(db_host, db_port)
