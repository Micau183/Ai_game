import tkinter as tk

class Rectangle:
    def __init__(self, canvas, x, y, width, height, idx, name):
        self.canvas = canvas
        self.x, self.y = x, y
        self.width, self.height = width, height
        self.id = canvas.create_rectangle(
            x, y, x + width * gps, y + height * gps,
            outline="black", fill="lightblue", tags=("rect", f"rect_{idx}")
        )
        # Placer le texte au centre du rectangle
        self.text_id = canvas.create_text(
            x + width * gps/2, y + height * gps/2, text=name, fill="black"
        )
    
    def move(self, dx, dy):
        self.canvas.move(self.id, dx, dy)
        self.canvas.move(self.text_id, dx, dy)  # Déplacer aussi le texte
        self.x += dx
        self.y += dy
    
    def set_position(self, x, y):
        self.x, self.y = x, y
        self.canvas.coords(self.id, x, y, x + self.width * gps, y + self.height * gps)
        # Mettre à jour la position du texte pour le centrer
        self.canvas.coords(self.text_id, x + self.width * gps/2, y + self.height * gps/2)
    
    def get_position(self):
        return self.x, self.y, self.width, self.height
    
    def set_name(self, name):
        # Mettre à jour le texte du rectangle
        self.canvas.itemconfig(self.text_id, text=name)
    
    def get_name(self):
        # Obtenir le texte du rectangle
        return self.canvas.itemcget(self.text_id, "text")


class RectanglePackingApp:
    def __init__(self, container_width, container_height, rectangles, margin, gps):
        self.root = tk.Tk()
        self.root.title("Rectangle Packing")
        self.container_width = container_width
        self.container_height = container_height
        self.margin = margin  # Ajouter la marge
        self.rectangles = []
        self.drag_data = {"item": None, "x": 0, "y": 0}
        
        # Calculer la taille du canevas en tenant compte des marges
        canvas_width = (container_width + 2*margin) * gps  # Marge à gauche et à droite
        canvas_height = (container_height + 2*margin) * gps  # Marge en haut et en bas
        self.canvas = tk.Canvas(self.root, width=canvas_width, height=canvas_height, bg="white")
        self.canvas.pack()
        
        self.draw_grid()
        self.init_rectangles(rectangles)

        # Ajouter le bouton pour afficher les positions
        self.button = tk.Button(self.root, text="Afficher positions", command=self.show_positions)
        self.button.pack()
        
        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
    
    def draw_grid(self):
        # Dessiner des lignes de la grille après la marge
        for x in range(self.margin * gps, (self.container_width + self.margin) * gps, gps):
            self.canvas.create_line(x, self.margin * gps, x, (self.container_height + self.margin) * gps, fill="gray")
        for y in range(self.margin * gps, (self.container_height + self.margin) * gps, gps):
            self.canvas.create_line(self.margin * gps, y, (self.container_width + self.margin) * gps, y, fill="gray")
    
    def init_rectangles(self, rectangles):
        for idx, (w, h, name) in enumerate(rectangles):
            # Positionner les rectangles avec une marge autour de la grille
            x = self.margin * gps  # Commencer après la marge
            y = idx * 25 + self.margin * gps  # Espacement entre les rectangles, avec une marge
            rect = Rectangle(self.canvas, x, y, w, h, idx, name)
            self.rectangles.append(rect)
    
    def on_press(self, event):
        item = self.canvas.find_closest(event.x, event.y)
        if item:
            for rect in self.rectangles:
                if rect.id == item[0]:
                    self.drag_data["item"] = rect
                    self.drag_data["x"] = event.x
                    self.drag_data["y"] = event.y
                    break
    
    def on_drag(self, event):
        if self.drag_data["item"]:
            dx = event.x - self.drag_data["x"]
            dy = event.y - self.drag_data["y"]
            self.drag_data["item"].move(dx, dy)
            self.drag_data["x"] = event.x
            self.drag_data["y"] = event.y
    
    def on_release(self, event):
        if self.drag_data["item"]:
            rect = self.drag_data["item"]
            x, y, w, h = rect.get_position()
            grid_x, grid_y = int(x // gps), int(y // gps)
            
            # Appliquer les restrictions seulement si le rectangle est dans la grille
            if grid_x >= self.margin and grid_y >= self.margin and grid_x + w <= self.container_width + self.margin and grid_y + h <= self.container_height + self.margin:
                rect.set_position(grid_x * gps, grid_y * gps)
            
            self.drag_data["item"] = None

    # Fonction pour afficher les positions des rectangles
    def show_positions(self):
        dico = {}
        for rect in self.rectangles:
            x, y, w, h = rect.get_position()
            name = rect.get_name()
            dico[name] = (x // gps - self.margin, y // gps - self.margin)
        
        print(dico)

    def run(self):
        self.root.mainloop()

container_w, container_h = 40, 20
gps = 20  # Grid pixel size
rectangles = [(3, 2, "rect 1"), (2, 5, "rect 2"), (10, 6, "rect 3"), (4, 5, "rect 4")]
margin = 5  # Ajouter une marge de 1 "case" autour de la grille
app = RectanglePackingApp(container_w, container_h, rectangles, margin, gps)
app.run()
