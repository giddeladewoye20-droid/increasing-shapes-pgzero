import pgzrun 
import random 

WIDTH=300
HEIGHT=300
TITLE="Increasing squares"

def draw():
    screen.clear()
    screen.fill("black")
    width=300
    height=100
    for i in range(6):
        box=Rect((0,0),(width,height))
        box.center=(150,150)
        screen.draw.rect(box,"dark green")
        width-=10
        height+=10











pgzrun.go()