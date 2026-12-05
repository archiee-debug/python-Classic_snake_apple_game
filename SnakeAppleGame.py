import tkinter as tk
import random

CELL = 20
ROW, COL = 20, 20

class Snake:
    def __init__(self):
        self.body = [(5, 5), (4, 5), (3, 5)]
        self.direction = "RIGHT"
        self.alive = True 

    def head(self):
        return self.body[0]

    def move(self, grow=False):
        x, y = self.head()
        if self.direction == "RIGHT":
            new_head = (x + 1, y)
        elif self.direction == "LEFT":
            new_head = (x - 1, y)
        elif self.direction == "UP":
            new_head = (x, y - 1)
        elif self.direction == "DOWN":
            new_head = (x, y + 1)
        else:
            return

        
        new_head = (new_head[0] % COL, new_head[1] % ROW)

        self.body.insert(0, new_head)
        if not grow:
            self.body.pop()

    def check_death(self):
      
        return self.head() in self.body[1:]


class Game:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=COL * CELL, height=ROW * CELL, bg="black")
        self.canvas.pack()
        self.snake = Snake()
        self.apple = Apple(self.snake)
        root.bind("<Up>", self.go_up)
        root.bind("<Down>", self.go_down)
        root.bind("<Left>", self.go_left)
        root.bind("<Right>", self.go_right)
        self.loop()

    def go_up(self, event):
        if self.snake.direction != "DOWN":
            self.snake.direction = "UP"

    def go_down(self, event):
        if self.snake.direction != "UP":
            self.snake.direction = "DOWN"

    def go_left(self, event):
        if self.snake.direction != "RIGHT":
            self.snake.direction = "LEFT"

    def go_right(self, event):
        if self.snake.direction != "LEFT":
            self.snake.direction = "RIGHT"

    def draw_cell(self, x, y, color):
        left = x * CELL
        top = y * CELL
        self.canvas.create_rectangle(left, top, left + CELL, top + CELL, fill=color)

    def draw(self):
        self.canvas.delete("all")
        ax, ay = self.apple.pos
        self.draw_cell(ax, ay, color="red")
        for x, y in self.snake.body:
            self.draw_cell(x, y, color="green")
        hx, hy = self.snake.head()
        self.draw_cell(hx, hy, color="lime")

        if not self.snake.alive:
            self.canvas.create_text(COL*CELL//2, ROW*CELL//2, text="GAME OVER", fill="white")

    def loop(self):
        if self.snake.alive:
            tail = self.snake.body[-1]
            self.snake.move()
            if self.apple.is_eaten():
                self.snake.body.append(tail)
                self.apple.respawn()
            if self.snake.check_death():
                self.snake.alive = False
        self.draw()
        self.root.after(120, self.loop)


class Apple:
    def __init__(self, snake):
        self.snake = snake
        self.pos = self.generate_apple()

    def generate_apple(self):
        while True:
            pos = (random.randrange(COL), random.randrange(ROW))
            if pos not in self.snake.body:
                return pos

    def is_eaten(self):
        return self.snake.head() == self.pos

    def respawn(self):
        self.pos = self.generate_apple()


root = tk.Tk()
root.title("Snake Game")
game = Game(root)
root.mainloop()
