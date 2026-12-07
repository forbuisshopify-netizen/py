"""გაუშვით ორ ტერმინალში: python script21.py server და python script21.py client."""
import argparse
import operator
import socket

ADDRESS = ("127.0.0.1", 5061)
OPERATIONS = {"add": operator.add, "sub": operator.sub,
              "mul": operator.mul, "div": operator.truediv}
COMMANDS = ["add 3 4", "mul 2.5 4", "div 1 0", "pow 2 3",
            "add 1", "add a b", "quit"]


def calculate(command):
    parts = command.split()
    if parts == ["quit"]:
        return "ნახვამდის"
    if len(parts) != 3:
        return "შეცდომა: ფორმატია: ბრძანება რიცხვი რიცხვი"
    operation, first, second = parts
    try:
        left, right = float(first), float(second)
    except ValueError:
        return "შეცდომა: არგუმენტები რიცხვები უნდა იყოს"
    if operation not in OPERATIONS:
        return f"შეცდომა: უცნობი ბრძანება {operation}"
    if operation == "div" and right == 0:
        return "შეცდომა: ნულზე გაყოფა"
    result = OPERATIONS[operation](left, right)
    return f"{result:g}"


def server():
    with socket.socket() as listener:
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        listener.bind(ADDRESS)
        listener.listen(1)
        print("სერვერი ელოდება კლიენტს...", flush=True)
        connection, _ = listener.accept()
        with connection, connection.makefile("r", encoding="utf-8") as commands:
            for line in commands:
                command = line.strip()
                connection.sendall((calculate(command) + "\n").encode("utf-8"))
                if command == "quit":
                    break


def client():
    with socket.create_connection(ADDRESS) as connection:
        with connection.makefile("r", encoding="utf-8") as replies:
            for command in COMMANDS:
                connection.sendall((command + "\n").encode("utf-8"))
                print(f"{command:<9} → {replies.readline().rstrip()}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("role", choices=["server", "client"])
    if parser.parse_args().role == "server":
        server()
    else:
        client()
