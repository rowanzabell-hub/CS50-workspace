import pgzrun

WIDTH = 800
HEIGHT = 600

alien = Actor('alien')
alien.pos = 400, 300


def draw():
    screen.fill("white")
    alien.draw()
    screen.draw.text(str(alien.x), (10, 10), color="black")

def update():
    if keyboard.right:
        alien.x += 2
    if keyboard.left:
        alien.x -= 2
    if keyboard.up:
        alien.y -= 2
    if keyboard.down:
        alien.y += 2

    # Get started:
    # Add controls so the alien can move in all 4 directions
# update() contrils the movement of the alien
#draw() shows the game on the screen

pgzrun.go()
