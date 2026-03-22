import pgzrun
import random

TITLE = "Collect The Scraps"
HEIGHT = 400

# width of the game window (in pixels)
WIDTH = 690

# List of scrap item image filenames
# These are the WRONG items the player shouldn't scrap
scrap = ["applecore.png", "bittendonut.png","rottenbanana.png","unwrappedsweet.png", "tinnedcan.png"]

# Empty list that will later store all falling objects (Actors)
items = []

# the last level of the game
finalLevel = 6

# the level the game starts on
currentLevel = 1

# Speed at which these items fall (not actually used yet )
startSpeed = 10


def draw():
    # use the global versions of scraps and items
    global scrap, items

    # clear the screen every frame so old drawings disappear
    screen.clear()

    # draw the background image at the top-left corner
    screen.blit("theearthbg.png", (0, 0))

    # loop through every item currently on screen
    for i in items:
        # draw each actor
        i.draw()


def makeItems(noOfExtraitems):
    # decide WHICH items should be created
    itemsTocreate = getOptiontoCreate(noOfExtraitems)

    # actually turn those image names into actors
    newItems = createItems(itemsTocreate)

    # send the list of actors back
    return newItems


def getOptiontoCreate(noOfExtraitems):
    # start with a fizzy can so there's ALWAYS one correct item
    itemsTocreate =  ["fizzycan.png"]

    # add random scrap items depending on the level
    for i in range(0, noOfExtraitems):
        # pick a random scrap image
        randomOption = random.choice(scrap)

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


# start the pygame zero game loop
pgzrun.go()
