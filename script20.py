"""გაუშვით ორ ტერმინალში: python script20.py server და python script20.py client."""
import argparse
import socket

ADDRESS = ("127.0.0.1", 5060)


def server():
    with socket.socket() as listener:
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        listener.bind(ADDRESS)
        listener.listen(1)
        print("სერვერი ელოდება კლიენტს...", flush=True)
        connection, _ = listener.accept()
        with connection:
            message = connection.recv(1024).decode("utf-8")
            print("მივიღეთ:", message)
            connection.sendall(message.upper().encode("utf-8"))
    print("სერვერი დასრულდა")


def client():
    with socket.create_connection(ADDRESS) as connection:
        connection.sendall("hello socket".encode("utf-8"))
        with connection.makefile("rb") as reply:
            print("პასუხი:", reply.read().decode("utf-8"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("role", choices=["server", "client"])
    if parser.parse_args().role == "server":
        server()
    else:
        client()
