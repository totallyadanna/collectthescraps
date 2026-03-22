import pgzrun
import random

TITLE = "Recycling The Paper Bags"
HEIGHT = 600

# width of the game window (in pixels)
WIDTH = 908

# List of plastic item image filenames
# These are the WRONG items the player shouldn't recycle
plastic = ["battery.png", "waterbottle.png","chips.png","plasticbag.png"]

# Empty list that will later store all falling objects (Actors)
items = []

# the last level of the game
finalLevel = 6

# the level the game starts on
currentLevel = 1

# Speed at which these items fall (not actually used yet )
startSpeed = 10

# one controlling when ythe game stops after clicking items the other the game completes
gameOver = False
gameComplete = False

def draw():
    # use the global versions of plastic and items
    global plastic, items, gameOver, gameComplete

    # clear the screen every frame so old drawings disappear
    screen.clear()

    # draw the background image at the top-left corner
    screen.blit("earthbackground.png", (0, 0))

    if gameOver:
        screen.draw.text("You clicked the wrong item",fontSize = 60, (404,300), color = "red")
    elif gameComplete:
        screen.draw.text("You won the game!",fontSize = 60, (404,300), color = "green")
    else:
        for i in items:
            # draw each actor (paper bag or plastic)
            i.draw()


def makeItems(noOfExtraitems):
    # decide WHICH items should be created
    itemsTocreate = getOptiontoCreate(noOfExtraitems)

    # actually turn those image names into actors
    newItems = createItems(itemsTocreate)

    # controls where the item stay at first level, increasing as levels go up
    layoutItems(newItems)

    #to make them fall from the top
    animateItems(newItems)
    # send the list of actors back
    return newItems


def getOptiontoCreate(noOfExtraitems):
    # start with a paper bag so there's ALWAYS one correct item
    itemsTocreate =  ["brownpaperbag.png"]

    # add random plastic items depending on the level
    for i in range(0, noOfExtraitems):
        # pick a random plastic image
        randomOption = random.choice(plastic)

        # add it to the list
        itemsTocreate.append(randomOption)

        # return the full list of images to create
    return itemsTocreate
    

    def update():
        global items

        # if there are NO items on screen
        # (like at the start of the game or after a level)
        if len(items) == 0:
            # create new items based on the current level
            items = makeItems(currentLevel)


def createItems(itemsTocreate):
    # empty list to store actor objects
    newItems = []

    # loop through each image filename
    for i in itemsTocreate:
        # create an actor using the image
        object = Actor(i)
    
        # add the actor to the list
        newItems.append(object)

    # return the list of actors
    return newItems

def layoutItems(itemsToLayout):
    numOfgaps = len(itemsToLayout) + 1
    gapSize = WIDTH / numOfgaps
    random.shuffle(itemsToLayout)
    # automatically assigns the index number to the values
    for i, j in enumerate(itemsToLayout):
        newX = (i+1) * gapSize
        j.x = newX

def handleGameComplete():
    global currentLevel, items, animations, gameComplete
    stopAnimation(animations)
    if currentLevel == finalLevel:
        gameComplete = True
    else:
        currentLevel += 1
        items = []
        animations = []

def animateItems(itemsToAnim):
    global animations
    for i in itemsToAnim:
        duration = startSpeed - currentLevel
        # keeps the item fixed at the centre
        i.anchor = ("centre", "bottom")
        animation = animate(i, duration = duration, y = HEIGHT, on_finished = handleGameOver)
        animations.append(animation)

def stopAnimation(animationToStop):
    for i in animationToStop:
        if i.running:
            i.stop()

def handleGameOver():
    global gameOver
    gameOver = True

def on_mouse_down(pos):
    global items, currentLevel
    for i in items:
        if i.collidepoint(pos):
            # if the paper bag clicked on screen
            if ("brownpaperbag.png") in i.image:
                handleGmaeComplete()
            else:
                handleGameOver()

# start the pygame zero game loop
pgzrun.go()