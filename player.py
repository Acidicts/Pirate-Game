import utils
import random

grid_addr = {
    "A": 0,
    "B": 1,
    "C": 2,
    "D": 3,
    "E": 4,
    "F": 5,
    "G": 6
}


class Player:
    def __init__(self, sock):
        self.sock = sock

        self.grid = []
        self.points = 0

        options = utils.get_grid_component()
        for _ in range(49):
            num = random.randint(0, len(options) - 1)
            self.grid.append(options[num])
            del options[num]

    def send_message(self, message):
        self.sock.send(message.encode('utf-8'))

    def receive_message(self):
        return self.sock.recv(4096)

    def close(self):
        self.sock.close()

    def turn(self, grid):
        col = grid_addr[grid[0]]
        row = int(grid[1]) - 1
        addr = (col, row)

        send_message = f"turn {grid}"

        if "points" in self.grid[addr[1]][addr[0]]:
            self.points += int(self.grid[addr[1]][addr[0]].split(" ")[0])

        if self.grid[addr[1]][addr[0]] == "choose_square":
            self.send_message("choose_square")
