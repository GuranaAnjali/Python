import tkinter as tk

class Circle:
    def __init__(self,canvas,x,y,radius,color="aqua"):
        self.canvas=canvas
        self.x=x
        self.y=y
        self.radius=radius
        self.color=color
    
    def draw(self):
        #***** Draw the circle on the canvas*******

        x0=self.x-self.radius
        y0=self.x-self.radius
        x1=self.x+self.radius
        y1=self.y+self.radius
        self.canvas.create_oval(x0,y0,x1,y1, fill=self.color)
app=tk.Tk()
app.title('Drawing circle using encapsulation')
canvas=tk.Canvas(app,bg="green",width=500,height=500)
canvas.pack()

circle1=Circle(canvas,200,200,100,'blue' )
circle1.draw()

if __name__=='__main__'