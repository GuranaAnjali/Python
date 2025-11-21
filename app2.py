import tkinter as tk

class Circle:
    def __init__(self,canvas,x,y,radius,color="aqua"):
        self.__canvas=canvas
        self.__x=x
        self.__y=y
        self.__radius=radius
        self.__color=color
    
    def draw(self):
        #***** Draw the circle on the canvas*******

        x0=self.__x-self.__radius
        y0=self.__x-self.__radius
        x1=self.__x+self.__radius
        y1=self.__y+self.__radius
        self.__canvas.create_oval(x0,y0,x1,y1, fill=self.__color)
    def set_x(self,x):
        self.__x=x
    
    def get_x(self,x):
        return self.__x
    
    def set_y(self,y):
        self.__y=y
    
    def get_y(self,y):
        return self.__y
    
    def set_radius(self,radius):
        self.__radius=radius
    
    def get_radius(self,radius):
        return self.__radius
    
    def set_color(self,color):
        self.__color=color
    
    def get_color(self,color):
        return self.__color
    
app=tk.Tk()
app.title('Drawing circle using encapsulation')
canvas=tk.Canvas(app,bg="green",width=500,height=500)
canvas.pack()

circle=Circle(canvas,200,200,100,'blue' )
circle.set_radius(100)
circle.set_color("blue")
circle.draw()

if __name__=='__main__':   
    app.mainloop()