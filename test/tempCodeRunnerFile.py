import numpy as np
import tkinter as tk

class RectanglePackingApp:
    def __init__(self, container_width, container_height, rectangles):
        self.root = tk.Tk()
        self.root.title("Rectangle Packing")
        self.container_width = container_width
        self.container_height = container_height
        self.rectangles = rectangles
        self.positions = [None] * len(rectangles)
        self.selected_rectangle = None
        self.drag_data = {"item": None, "x": 0, "y": 0, "width": 0, "height": 0}
        
        self.canvas = tk.Canvas(self.root, width=(container_width + 5) * 20, height=container_height * 20, bg="white")
        self.canvas.pack()
        
        self.draw_grid()
        self.draw_rectangles()
        
        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
    
    def draw_grid(self):
        for x in range(0, self.container_width * 20, 20):
            self.canvas.create_line(x, 0, x, self.container_height * 20, fill="gray")
        for y in range(0, self.container_height * 20, 20):
            self.canvas.create_line(0, y, self.container_width * 20, y, fill="gray")
    
    def draw_rectangles(self):
        self.canvas.delete("rect")
        for idx, (w, h) in enumerate(self.rectangles):
            x = (self.container_width + 1) * 20  # Position initiale à droite
            y = idx * 25  # Espacement entre les rectangles
            rect_id = self.canvas.create_rectangle(
                x, y, x + w * 20, y + h * 20,
                outline="black", fill="lightblue", tags=("rect", f"rect_{idx}")
            )
            self.positions[idx] = (x, y, w, h)
    
    def on_press(self, event):
        item = self.canvas.find_closest(event.x, event.y)
        if item:
            self.drag_data["item"] = item[0]
            self.drag_data["x"] = event.x
            self.drag_data["y"] = event.y
            for idx, (x, y, w, h) in enumerate(self.positions):
                if self.canvas.coords(item[0]) == [x, y, x + w * 20, y + h * 20]:
                    self.drag_data["width"] = w
                    self.drag_data["height"] = h
                    break
    
    def on_drag(self, event):
        if self.drag_data["item"]:
            dx = event.x - self.drag_data["x"]
            dy = event.y - self.drag_data["y"]
            self.canvas.move(self.drag_data["item"], dx, dy)
            self.drag_data["x"] = event.x
            self.drag_data["y"] = event.y
    
    def on_release(self, event):
        if self.drag_data["item"]:
            x, y, _, _ = self.canvas.coords(self.drag_data["item"])
            grid_x, grid_y = int(x // 20), int(y // 20)
            w, h = self.drag_data["width"], self.drag_data["height"]
            if 0 <= grid_x + w <= self.container_width and 0 <= grid_y + h <= self.container_height:
                self.canvas.coords(
                    self.drag_data["item"],
                    grid_x * 20, grid_y * 20, (grid_x + w) * 20, (grid_y + h) * 20
                )
            self.drag_data["item"] = None
    
    def run(self):
        self.root.mainloop()

container_w, container_h = 10, 10
rectangles = [(3, 2), (5, 3), (2, 2), (4, 4), (1, 5)]
app = RectanglePackingApp(container_w, container_h, rectangles)
app.run()
