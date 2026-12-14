import pgzrun

WIDTH = 800
HEIGHT = 600
SPEED = 5
BALLSPEED = 4
alien = Actor('alien')
ball = Actor ('ball')
lives=3

alien.pos = 400, 300
ball.vx=BALLSPEED
ball.vy=BALLSPEED
ball.topleft = 0,0

def draw():
    global lives
    screen.fill("light pink")
    alien.draw()
    ball.draw()
    screen.draw.text(str(lives), (10, 10), color="black")
    if alien.colliderect(ball):
        screen.draw.text("YOU LOSE!" , (300, 250), color="red", fontsize=50)
        lives -= 1
        alien.pos = 400,300
        ball.topleft = 0, 0
        ball.vx = BALLSPEED
        ball.vy = BALLSPEED
def move_ball():
    ball.x += ball.vx
    ball.y += ball.vy
    if ball.right >= WIDTH:
        ball.vx = -BALLSPEED
    if ball.left <= 0:
        ball.vx = BALLSPEED
    if ball.bottom >= HEIGHT:
        ball.vy = -BALLSPEED
    if ball.top <= 0:
        ball.vy = BALLSPEED

def move_alien():
    if keyboard.right:
        alien.x += SPEED
    if keyboard.left:
        alien.x -= SPEED
    if keyboard.up:
        alien.y -= SPEED
    if keyboard.down:
        alien.y += SPEED
    if alien.x > WIDTH:
        alien.x = WIDTH
    if alien.x < 0:
        alien.x = 0
    if alien.y > HEIGHT:
        alien.pos = HEIGHT
    if alien.y < 0:
        alien.x = 0
    if alien.right > WIDTH:
        alien.x  = WIDTH
    if alien.x < 0:
        alien.x = 0
    if alien.y < 0:
        alien.y = 0
    if alien.y > HEIGHT:
        alien.y = HEIGHT

def update():
    if not alien.colliderect(ball):
        move_alien()
        move_ball()


    # Get started:
    # Add controls so the alien can move in all 4 directions

pgzrun.go()
