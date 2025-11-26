import tkinter as tk
import random
from round import Round
class React(tk.Tk):
    def __init__(self):
        super().__init__()
        #Window Settings
        self.title("ReacTester")
        self.geometry("1320x665")
        self.width = 1320
        self.height = 665
        #Canvas
        self.canvas = tk.Canvas(self, bg="Black")
        self.canvas.pack(expand=True, fill="both")
        #Starting scores
        self.p1_score = 0
        self.p2_score = 0
        #Player rounds
        #Show Title
        self.show_title()
        #Binding keys
        self.bind_all("<Key>", self.onkey)

        
        
    #Updating score label
    def update_scores(self):
        self.canvas.itemconfig(self.p1_score_label, text=f"Score: {self.p1_score}")
        self.canvas.itemconfig(self.p2_score_label, text=f"Score: {self.p2_score}")
    #Detect Key pressing    
    def onkey(self, event):
        #Player 1 keys(wasd)
        mapping_p1 = {"w":"Up",
                      "a":"Left",
                      "s":"Down",
                      "d":"Right"}
        if event.keysym.lower() in mapping_p1:
            if self.round_p1.get_user_input(mapping_p1[event.keysym]):
                self.p1_score += 1
                self.round_p1.restart()
            else:
                self.p1_score -= 1
            
        if event.keysym in ["Left","Right","Up","Down"]:
            if self.round_p2.get_user_input(event.keysym):
                self.p2_score += 1
                self.round_p2.restart()
            else:
                self.p2_score -= 1
        self.update_scores()
    #Show title Function
    def show_title(self):
        self.canvas.create_text(647,160, 
                                text="REACTESTER", 
                                fill="white", 
                                font=("Agency FB", 75, "bold"))
        self.canvas.create_text(647,161, 
                                text="REACTESTER", 
                                fill="purple", 
                                font=("Agency FB", 75, "bold"))
        self.canvas.create_arc(250,30,350,400, 
                               fill="blue", 
                               outline="purple")
        self.canvas.create_arc(945,30,1045,400, 
                               fill="red", 
                               outline="purple", 
                               start=180, 
                               extent=-90)
        self.start_button = tk.Button(self.canvas,
                                      anchor="center", 
                                      text="Start", 
                                      bg="light blue", 
                                      font=("Montserrat", 13, "bold"),
                                      command=self.start_round)
        self.round_start = self.canvas.create_window(640,400,window=self.start_button)
        
    #Starting round Method
    def start_round(self): 
        self.canvas.delete("all")
        self.p1_score_label = self.canvas.create_text(22,10, text=f"Score: {self.p1_score}", fill="White", anchor="nw")
        self.p2_score_label = self.canvas.create_text(1200,10, text=f"Score: {self.p2_score}", fill="white", anchor="ne")
        self.canvas.create_line(647,0,647,665,fill="white")
        self.round_p1 = Round(self.canvas, side="left")
        self.round_p2 = Round(self.canvas, side="right") # Round takes self.canvas as master
        #By setting self.current_round to be Round(self.canvas) this also sets off the init method within Round thus running all methods that are in the initialization of Round
if __name__ == "__main__":
    React().mainloop()