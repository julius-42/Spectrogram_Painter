import tkinter as tk
import numpy as np
import wave


"""
TODO LIST:

1. default time and freq range
2. generate signal
3. download audio file
4. custom shit

"""

class Grid:

    def __init__(self, w, h, size):
        self.width = w
        self.height = h
        self.size = size
        self.maxfreq = 1000
        self.rects = {}
        self.root = tk.Tk()
        self.can = tk.Canvas(self.root, width=w, height=h, bg="#094a91")
        self.can.pack()
        self.generate = tk.Button(self.root, text="Generate", command=self.generate).pack()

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
        if (x, y) not in self.rects:          # only draw once per cell
            self.rects[(x, y)] = self.can.create_rectangle(
                x, y, x + self.size, y + self.size, fill="red", outline="")

    def unselect(self, event):
        x, y = self.cell(event)
        if (x, y) in self.rects:              # only delete if something's there
            self.can.delete(self.rects.pop((x, y)))

    def generate(self):
        print(self.rects)
        
        with wave.open("output.wav", "wb") as f:
            f.setnchannels(1)        # mono
            f.setsampwidth(2)        # 2 bytes = 16 bit
            f.setframerate(44100)

            for i in range(0, self.width, self.size):

                signal = self.gen_segment(i)

                # convert from float (-1..1) to 16-bit integers
                data = (signal * 32767).astype(np.int16)

                f.writeframes(data.tobytes())


    def gen_segment(self, seg):
        
        t = np.arange(int(44100 * self.size * 0.01)) / 44100           # time axis in seconds
        signal = np.zeros(int(44100 * self.size * 0.01))
        amp = self.size / self.height

        for y in range(0, self.height, self.size):
            if (seg,y) in self.rects:
                freq = self.maxfreq - y    
                signal += amp * np.sin(2 * np.pi * freq * t)

        return signal 



if __name__ == "__main__":
    grid = Grid(700, 500, 20)