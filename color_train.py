from uib_inf100_graphics.simple import canvas, display

def color_train_A(canvas,x,y,colors):

    for color in colors:
        canvas.create_rectangle(x,y,x+20,y+20, fill=color)
        x=x+20

if __name__ == '__main__':
     from uib_inf100_graphics.simple import canvas, display
     color_train_A(canvas,x,y,colors)
     display(canvas)

