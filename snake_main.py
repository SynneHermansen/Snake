from snake_view import draw_board
from color_train import color_train_A
import random

def app_started(app):
    app.direction='east'
    app.info_mode=False
    app.board=[
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0,-1, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 2, 3, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
]
    app.snake_size=3
    app.head_pos=(3,4)
    app.state='start'
    app.timer_delay = 200

def timer_fired(app):
        if app.info_mode== False:
            if app.state=='active':
                move_snake(app)


def key_pressed(app, event):
    if event.key=='Enter':
        app.state='active'

    if event.key== 'i':
        app.info_mode= not app.info_mode

    if app.state== 'active':    
        if event.key== 'Up':
            app.direction='north'
        elif event.key== 'Down':
            app.direction= 'south'
        elif event.key== 'Left':
            app.direction= 'west'
        elif event.key== 'Right':
            app.direction= 'east'
        elif event.key=='p':
            app.state='pause'
        
        if event.key=='Space':
            move_snake(app)
    elif app.state == 'pause':
        if event.key == 'p':
            app.state = 'active'
        elif event.key== 's':
            app_started(app)
            app.state='active'

    if app.state=='gameover':
        if event.key=='r':
            app_started(app)
            app.state='active'

    elif app.state=='start':
        if event.key=='1':
            app.timer=100
        elif event.key=='2':
            app.timer=150
        elif event.key=='3':
            app.timer=200
        elif event.key=='4':
            app.timer=240


def get_next_head_position(head_pos,direction):
    if direction == "north":
        head_pos = (head_pos[0] - 1, head_pos[1])  
    elif direction == "south":
        head_pos = (head_pos[0] + 1, head_pos[1])  
    elif direction == "west":
        head_pos = (head_pos[0], head_pos[1] - 1)  
    elif direction == "east":
        head_pos = (head_pos[0], head_pos[1] + 1)

    return head_pos

def subtract_one_from_all_positives(grid):
    for rad in range(len(grid)):
        for kol in range(len(grid[rad])):
            if grid[rad][kol]>0:
                grid[rad][kol]-=1

def add_apple_at_random_location(grid):
    while True:
        random_rad = random.choice(range(len(grid)))  
        random_kol = random.choice(range(len(grid[random_rad])))

        if grid[random_rad][random_kol]==0:
            grid[random_rad][random_kol]=-1
            break

def is_legal_move(pos,board):
    rad, kol = pos
    if rad in range(len(board)):
        if kol in range(len(board[0])):
            if board[rad][kol] <= 0:
                return True
    return False
score=[]
highscore=[0]
def move_snake(app):
    global score, highscore
    temp_head_pos =get_next_head_position(app.head_pos,app.direction)
    if not is_legal_move(temp_head_pos,app.board):
        app.state='gameover'
        score.append(app.snake_size)
        if app.snake_size > highscore[0]:
            highscore[0] = app.snake_size
        return score
        
    
    app.head_pos = temp_head_pos
    rad, kol = app.head_pos
    if app.board[rad][kol]== -1:
        app.snake_size+=1
        add_apple_at_random_location(app.board)
    else:
        subtract_one_from_all_positives(app.board)
    app.board[rad][kol]=app.snake_size
        
    if app.snake_size== 54:
        app.state='winner'
        score = []
        score.append(app.snake_size)
        return score



def redraw_all(app, canvas):
    if app.info_mode==True:
        canvas.create_text(250,10, text=f'{app.head_pos=} {app.snake_size=} {app.direction=}{app.state=}')
    
    if app.state=='active':
        canvas.create_rectangle(0,0,500,400,fill='#A3C1AD')
        draw_board(canvas,25,25,475,375,app.board,app.info_mode)
        

    elif app.state=='gameover':
        #Tekst
        canvas.create_rectangle(0,0,500,400,fill='lightpink')
        canvas.create_text(250,90,text='Game Over',font=('Times', 50, 'italic bold'))
        canvas.create_text(250,150,text='Press "r" for å starte på nytt',font=('Times', 20, 'italic bold'),fill='red')
        canvas.create_text(250,330,text=f'Din score er: {score}',font=('Times', 20, 'italic bold'),fill='black')
        canvas.create_text(250,360,text=f'Highscore: {highscore}',font=('Times', 20, 'italic bold'),fill='black')
        #Fjes
        canvas.create_oval(200,200,300,300,fill='#FAEBD7')
        #Høyre øye + tåre
        canvas.create_oval(223,233,233,243,fill='black')
        canvas.create_polygon(222,243,213,253,222,253,fill='lightblue', width=1, outline='lightblue')
        canvas.create_oval(213,248,222,263,fill='lightblue', outline='lightblue')

        #Venstre øye + tåre
        canvas.create_oval(277,233,267,243,fill='black')
        canvas.create_polygon(278,243,288,253,277,253,fill='lightblue', width=1, outline='lightblue')
        canvas.create_oval(287,248,278,263,fill='lightblue', outline='lightblue')
        
        #Munn
        canvas.create_line(223,277,250,255,277,277,width=5, smooth=True)
       
    
    elif app.state=='start':
        a=['lightgreen','lightgreen','lightgreen','lightgreen','lightgreen','lightgreen','lightgreen']
        canvas.create_rectangle(0,0,500,400,fill='#A3C1AD')
        color_train_A(canvas, 40, 360,a)
        color_train_A(canvas,160,340,a)
        color_train_A(canvas,280,360,['lightgreen','lightgreen','lightgreen'])
        color_train_A(canvas,320,340,['lightgreen','lightgreen'])
        color_train_A(canvas,390,340,['red'])
        canvas.create_oval(350,345,355,350,fill='black')

        canvas.create_text(250,50,text='Velkommen til Snake  ',font=('Times', 30, 'italic bold'),fill='black')
        canvas.create_text(250,90,text='Laget av Synne, 09.10.24',font=('Times', 20, 'italic bold'),fill='black')
        canvas.create_rectangle(50,130,450,300,fill='red',outline='lightblue')
        canvas.create_text(250,170,text='Trykk "Enter" for å starte, og deretter trykk "i" for å sette igang slangen',
                           font=('Times', 16, 'italic bold'), width=400, fill='white')
        canvas.create_text(250,250,text='Velg vanskelighetsgrad fra 1-4 ved å trykke på tastaturet',font=('Times', 16, 'italic bold'),fill='white', width=400)
    
    elif app.state=='pause':
        canvas.create_rectangle(0,0,500,400,fill='#A3C1AD')
        draw_board(canvas,25,25,475,375,app.board,app.info_mode)
        canvas.create_rectangle(100,100,400,300,fill='lightblue')
        canvas.create_text(250,130,text='PAUSE',font=('Times', 30, 'italic bold'),fill='red')
        canvas.create_text(250,180,text='Trykk "p" for å fortsette spillet',
                           font=('Times', 16, 'italic bold'),fill='black',width=280)
        canvas.create_text(250,240,text='Trykk "s" for å starte spillet på nytt',
                           font=('Times', 16, 'italic bold'),fill='black',width=280)
    
    elif app.state=='winner':
        canvas.create_rectangle(0,0,500,400,fill='#A3C1AD')
        canvas.create_text(250,100,text='WOHOOOOOOO, DU VANT',font=('Times', 40, 'italic bold'),fill='red', width=400)



if __name__ == '__main__':
    from uib_inf100_graphics.event_app import run_app
    run_app(width=500, height=400, title='Snake')
