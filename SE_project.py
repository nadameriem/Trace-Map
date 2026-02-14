import tkinter as tk

class TrafficLight:
    def __init__(self, root):
        self.root = root
        self.root.title("Traffic Light - Timer Synchronization")

        # Create dropdown for choosing interval
        self.interval_var = tk.IntVar(value=3)
        tk.Label(root, text="Choose light duration (seconds):").pack()
        tk.OptionMenu(root, self.interval_var, 1, 2, 3, 4, 5).pack()

        # Canvas for lights
        self.canvas = tk.Canvas(root, width=120, height=260, bg="black")
        self.canvas.pack(pady=10)

        # Draw lights (3 circles)
        self.red_light = self.canvas.create_oval(30, 20, 90, 80, fill="grey")
        self.yellow_light = self.canvas.create_oval(30, 100, 90, 160, fill="grey")
        self.green_light = self.canvas.create_oval(30, 180, 90, 240, fill="grey")

        # Start button
        tk.Button(root, text="Start", command=self.start_cycle).pack(pady=5)

        self.current = "red"

    def start_cycle(self):
        self.update_lights()

    def update_lights(self):
        # Turn all lights off
        self.canvas.itemconfig(self.red_light, fill="grey")
        self.canvas.itemconfig(self.yellow_light, fill="grey")
        self.canvas.itemconfig(self.green_light, fill="grey")

        # Get selected interval
        interval = self.interval_var.get() * 1000  # convert to ms

        # Switch lights based on current state
        if self.current == "red":
            self.canvas.itemconfig(self.red_light, fill="red")
            self.current = "green"
        elif self.current == "green":
            self.canvas.itemconfig(self.green_light, fill="green")
            self.current = "yellow"
        elif self.current == "yellow":
            self.canvas.itemconfig(self.yellow_light, fill="yellow")
            self.current = "red"

        # Timer interrupt (auto-calls itself after interval)
        self.root.after(interval, self.update_lights)

# Run app
root = tk.Tk()
TrafficLight(root)
root.mainloop()
