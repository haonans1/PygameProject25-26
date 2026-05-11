from gamelib import *
game = Game(800,600,"Hazardous Highway")

def car_update(lr,ud):
    car.draw()
    if keys.Pressed[K_a] and car.x >= 100:
        car.x -= lr

    if keys.Pressed[K_d] and car.x <= 670:
        car.x += lr

    if keys.Pressed[K_w]:
        car.y -= ud

    if keys.Pressed[K_s]:
        car.y += ud

    if keys.Pressed[K_LEFT] and car.x >= 100:
        car.x -= lr

    if keys.Pressed[K_RIGHT] and car.x <= 670:
        car.x += lr

    if keys.Pressed[K_UP]:
        car.y -= ud

    if keys.Pressed[K_DOWN]:
        car.y += ud

Barrier = Image("images/Barrier.png", game)
Barrier.resizeBy(-87)
Barrier.y = randint(-100, 0)
Barrier.x = randint(200, 600)
Barrier.setSpeed(3, 180)
#Barrier.collisionBorder = "rectangle"

Cone = Image("images/Cone.png", game)
Cone.resizeBy(-94)
Cone.y = randint(-100, 0)
Cone.x = randint(200, 600)
Cone.setSpeed(3, 180)
#Cone.collisionBorder = "circle"


car = Image("images/car3.png", game)
car.resizeBy(-73)
car.y = 530
car.health = 1
#car.collisionBorder = "rectangle"

#bar
score = Shape("bar", game, game.score, 10,(0,255,0))
score.moveTo(50, 75)

#DestroyedLane
DestroyedLane = Animation("images/DestroyedLane1.png", 30, game, 7050/30, 1023, 6)
DestroyedLane.resizeBy(-40)
DestroyedLane.x = 625

topviewroad = Image("images/topviewroad.png", game)
topviewroad.resizeTo(game.width,game.height)
game.setBackground(topviewroad)

f1 = Font(black, 90, black, "Times New Roman")
f2 = Font(green, 150, white, "Times New Roman")
f3 = Font(red, 150, white, "Times New Roman")
f4 = Font(white, 30, black, "Times New Roman")

#sounds
crash = Sound("sounds/crash.mp3",0)

#start
play = Image("images/play.png", game)
play.resizeBy(-50)
play.y = 300

howto = Image("images/howto.png", game)
howto.resizeBy(-50)
howto.y = 395
howtoText = Image("images/howto2.png", game)
howtoText.visible = False
howtoText.resizeTo(game.width,game.height)

story = Image("images/story.png", game)
story.resizeBy(-50)
story.y = 500
storyText = Image("images/storyimage.png", game)
storyText.visible = False
storyText.resizeTo(game.width,game.height)

car1 = Image("images/car4.png", game)
car1.resizeBy(-89)
mouse.visible = False

while not game.over:
    game.processInput()
    game.scrollBackground("down",2)
    game.drawText("Hazardous Highway", 50, 130, f1)
    howto.draw()
    play.draw()
    story.draw()
    storyText.draw()
    howtoText.draw()
    car1.moveTo(mouse.x, mouse.y)
    
    if car1.collidedWith(play,"rectangle") and mouse.LeftClick:
        game.over = True

    if car1.collidedWith(howto,"rectangle") and mouse.LeftClick:
        howtoText.visible = True

    if car1.collidedWith(story,"rectangle") and mouse.LeftClick:
        storyText.visible = True
        
    if keys.Pressed[K_SPACE]:
        storyText.visible = False
        howtoText.visible = False

    game.update(30)
game.over = False
#level 1
while not game.over:
    game.processInput()
    game.scrollBackground("down",2)
    game.drawText("Level 1", 50, 25, f4)
    Cone.move()
    car1.moveTo(mouse.x, mouse.y)
    
    if Cone.y > 700:
        Cone.y = randint(-100, 0)
        Cone.x = randint(100, 600)
        game.score += 1
        
    car_update(4,5)

    if Cone.collidedWith(car, "rectangle"):
        crash.play()
        car.health = 0
    #
    if Cone.collidedWith(car1, "rectangle"):
        Cone.speed = 1
    else:
        Cone.speed = 3
    #
    if game.score == 3 or car.health == 0:
        game.over = True

    score.width = 100 - game.score * 33
    score.draw()
    
    #game.drawText(3 - game.score, 50, 75)

    game.update(60)

#LEVEL2
game.score = 0
Barrier.setSpeed(3, 180)
game.over = False
while not game.over:
    game.processInput()
    game.scrollBackground("down",3)
    game.drawText("Level 2", 50, 25, f4)
    Cone.move()
    Barrier.move()
    car1.moveTo(mouse.x, mouse.y)

    if Cone.y > 700:
        Cone.y = randint(-100, 0)
        Cone.x = randint(200, 600)
        game.score += 1

    if Barrier.y > 700:
        Barrier.y = randint(-300, 0)
        Barrier.x = randint(100, 600)
        game.score += 1

    if car.collidedWith(Cone) or car.collidedWith(Barrier):
        crash.play()
        car.health = 0

    #
    if Cone.collidedWith(car1, "rectangle"):
        Cone.speed = 1
    else:
        Cone.speed = 3
    if Barrier.collidedWith(car1, "rectangle"):
        Barrier.speed = 2
    else:
        Barrier.speed = 3
    #    
    if game.score == 10 or car.health == 0:
        game.over = True
    
    score.width = 100 - 100/10 *game.score
    score.draw()
    
    #game.drawText(10 - game.score, 50, 75)    
    car_update(4,5)
    game.update(60)

explosion = Animation("images/explosion2.png", 14, game, 512/4, 512/4)
explosion.resizeBy(150)
explosion.visible = False

#level 3
game.score = 0
Barrier.setSpeed(4, 180)
game.over = False
while not game.over:
    game.processInput()
    game.scrollBackground("down",4)
    game.drawText("Level 3", 50, 25, f4)
    Cone.move()
    Cone.visible = False
    Barrier.move()
    car1.moveTo(mouse.x, mouse.y)
    DestroyedLane.draw()

    if Barrier.y > 700:
        Barrier.y = randint(-300, -100)
        Barrier.x = randint(150, 500)
        game.score += 1
        Barrier.speed += 1/10
    #
    if Barrier.collidedWith(car1, "rectangle"):
        car1.visible = False
        explosion.visible = True
        explosion.moveTo(car1.x, car1.y)
        Barrier.y = 800
    #
    if (car.collidedWith(Barrier,"rectangle")):
        crash.play()
        car.health = 0

    if car.collidedWith(DestroyedLane,"rectangle"):
        game.score -= 1/50
        car_update(2,3)
    else:
        car_update(4,5)

    if game.score >= 12 or car.health == 0 or game.score <= -5:
        game.over = True

    score.width = 100 - 100/12 *game.score
    score.draw()
    
    #game.drawText(15 - game.score, 50, 75)    
    game.update(100)

#ending
if car.health == 0:
    game.setMusic("sounds/lose.mp3")
else:
    game.setMusic("sounds/win.mp3")
game.playMusic()

game.over = False
while not game.over:
    game.processInput()
    game.scrollBackground("down",3)

    if car.health == 1 and game.score >= 12:
        game.drawText("You Win", 125, 150, f2)
    else:
        game.drawText("You Lose", 125, 150, f3)

    game.update(30)
game.quit()






'''
D =Image("images/DestroyedLane.png", game)
D.setSpeed(2, 180)
D.resizeBy(-40)
D.x = 625
#D.collisionBorder = "rectangle"
D1 =Image("images/DestroyedLane.png", game)
D1.setSpeed(2, 180)
D1.resizeBy(-40)
D1.x = 625
D1.y = D.y -604
#D1.collisionBorder = "rectangle"
'''
