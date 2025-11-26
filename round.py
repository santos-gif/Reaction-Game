import tkinter as tk
import random
class Round:
    def __init__(self, canvas, side="left",color="red"):
        self.canvas = canvas #This becomes React.canvas
        self.side = side
        self.direction = random.choice(["Down","Right","Up","Left"])
        self.color = color
        if self.side == "left":
            self.x_offset = -300
        else:
            self.x_offset = 330
            self.color = "blue"
        self.arrow_id = self.draw_arrow()
    #Detect User input
    def get_user_input(self, key):
        return self.direction == key
    def draw_arrow(self):
        
        if self.direction == "Left":
            return self.canvas.create_line(500+self.x_offset, 282, 400+self.x_offset, 282, 
                                           arrow="last", width=8, fill=self.color)
        elif self.direction == "Right":
            return self.canvas.create_line(750+self.x_offset, 282, 850+self.x_offset, 282, 
                                           arrow="last", width=8, fill=self.color)
        elif self.direction == "Up":
            return self.canvas.create_line(627+self.x_offset, 232, 627+self.x_offset, 132, 
                                           arrow="last", width=8, fill=self.color)
        elif self.direction == "Down":
            return self.canvas.create_line(627+self.x_offset, 400, 627+self.x_offset, 500, 
                                           arrow="last", width=8, fill=self.color)
    #Helper function for restarting arrows
    def restart(self):
        self.canvas.delete(self.arrow_id)
        self.direction = random.choice(["Up","Down","Left","Right"])
        self.arrow_id = self.draw_arrow()

    
