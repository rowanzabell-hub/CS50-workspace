import pgzrun

WIDTH = 800
HEIGHT = 600
speed = 5


alien = Actor('alien')
alien.pos = 400, 300
ball = Actor ('ball')
ball.topleft = 0,0


def draw():
    screen.fill("white")
    alien.draw()
    ball.draw()
    screen.draw.text(str(alien.x), (10, 10), color="black")

def move_alien():
    if keyboard.right:
        alien.x += speed
    if keyboard.left:
        alien.x -= speed
    if keyboard.up:
        alien.y -= speed
    if keyboard.down:
        alien.y += speed
    #if alien.x > WIDTH:
        #alien.pos = 400, 300
    #if alien.x < 0:
       # alien.pos = 400,300
    #if alien.y > HEIGHT:
        #alien.pos = 400,300
    #if alien.y < 0:
       # alien.pos = 400,300
    if alien.right > WIDTH:
        alien.right = WIDTH
    if alien.left < 0:
        alien.left = 0
    if alien.top < 0:
        alien.top = 0
    if alien.bottom > HEIGHT:
        alien.bottom = HEIGHT
def update():
    move_alien()


    # Get started:
    # Add controls so the alien can move in all 4 directions

pgzrun.go()
