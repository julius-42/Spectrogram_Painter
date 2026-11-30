import tkinter as tk


"""
TODO LIST:

1. default time and freq range
2. generate signal
3. download audio file
4. custom shit

"""

class Grid:

    def __init__(self, w, h, size):
        self.size = size
        self.cells = {}
        self.root = tk.Tk()
        self.can = tk.Canvas(self.root, width=w, height=h, bg="white")
        self.can.pack()

        self.can.bind("<Button-1>", self.select)
        self.can.bind("<B1-Motion>", self.select)
        self.can.bind("<Button-3>", self.unselect)
        self.can.bind("<B3-Motion>", self.unselect)
        self.root.bind("q", self.quit)

        self.root.mainloop()

    def quit(self, event):
        self.root.destroy()

    def cell(self, event):
        return ((event.x // self.size) * self.size,
                (event.y // self.size) * self.size)

    def select(self, event):
        x, y = self.cell(event)
        if (x, y) not in self.cells:          # only draw once per cell
            self.cells[(x, y)] = self.can.create_rectangle(
                x, y, x + self.size, y + self.size, fill="black", outline="")

    def unselect(self, event):
        x, y = self.cell(event)
        if (x, y) in self.cells:              # only delete if something's there
            self.can.delete(self.cells.pop((x, y)))



if __name__ == "__main__":
    grid = Grid(700, 500, 50)