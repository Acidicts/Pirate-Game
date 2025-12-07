from player import Player

class Game:
    def __init__(self):
        self.players = []
        self.action_queue = []

        self.positions_left = []
        for i in range(7):
            for char in "ABCDEFG":
                self.positions_left.append(f"{char}{i+1}")

    def broadcast(self, message):
        for player in self.players:
            player.send_message(message)

    def add_player(self, sock):
        self.players.append(Player(sock))

    def get_player_by_sock(self, sock):
        for player in self.players:
            if player.sock == sock:
                return player
        return None

    def run(self):
        while len(self.players) < 2:
            pass
        self.broadcast("GAME START")
        while self.positions_left:
            for player in self.players:
                player.send_message("YOUR TURN")
                while True:
                    message = player.receive_message().decode('utf-8')
                    if message.startswith("turn"):
                        _, grid = message.split()
                        if grid in self.positions_left:
                            self.positions_left.remove(grid)
                            player.turn(grid)
                            break
                        else:
                            player.send_message("INVALID MOVE")
                    elif "choose_square" in message:
                        self.action_queue.append(message)


if __name__ == '__main__':
    game = Game([])
    game.run()