import tkinter as tk
import math
import time

class RiggedWheel:
    def __init__(self, root):
        self.root = root
        self.root.title("Wheel of Fate")
        self.canvas = tk.Canvas(root, width=500, height=500, bg="white") #this is the change
        self.canvas.pack()
        
        self.options = [("Become a Femboy", "pink"), ("Cut your hair", "skyblue")]
        self.angles = [1, 359]  
        self.start_angle = 0

        self.draw_wheel()
        self.button = tk.Button(root, text="Spin the Wheel!", command=self.spin)
        self.button.pack(pady=20)

        self.result_label = tk.Label(root, text="", font=("Arial", 16))
        self.result_label.pack(pady=10)

    def draw_wheel(self, offset=0):
        self.canvas.delete("all")
        start = offset - 90  
        for (option, color), angle in zip(self.options, self.angles):
            self.canvas.create_arc(50, 50, 450, 450,
                                   start=start, extent=angle,
                                   fill=color, outline="black")
            mid_angle = math.radians(start + angle / 2)
            x = 250 + 150 * math.cos(mid_angle)
            y = 250 - 150 * math.sin(mid_angle)
            self.canvas.create_text(x, y, text=option, font=("Arial", 10, "bold"))
            start += angle

        
        self.canvas.create_polygon(245, 10, 255, 10, 250, 40, fill="red")

    def spin(self):
        self.result_label.config(text="")
        spin_time = 5  
        fps = 60
        frames = spin_time * fps

        final_angle = 179  
        total_rotation = 360 * 6 + final_angle  

        for frame in range(frames):
            t = frame / frames
            progress = 1 - (1 - t) ** 3  
            angle = progress * total_rotation
            self.draw_wheel(angle % 360)
            self.root.update()
            time.sleep(1 / fps)

        self.draw_wheel(final_angle % 360)
        self.result_label.config(text="Result: Become a Femboy 🎉", fg="deeppink")


if __name__ == "__main__":
    root = tk.Tk()
    app = RiggedWheel(root)
    root.mainloop()
