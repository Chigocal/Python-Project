import random 
import turtle

tim = turtle.Turtle()
tim.shape('turtle')
turtle.colormode(255)

def random_colour():
	r = random.randint(0,255)
	g = random.randint(0,255)
	b = random.randint(0,255)
	colour = (r,g,b)
	return colour

def shapes():
	for n in range(3,11):
		angle = 360/n
		tim.color(random_colour())
		for i in range(n):
			tim.right(angle)
			tim.forward(100)		

def dashed_move():
	for i in range(15):
		tim.forward(10)
		tim.penup()
		tim.forward(10)
		tim.pendown()
		
def random_walk():
	direction = [0,90,180,270]
	tim.pensize(10)
	tim.speed(0)
	for n in range(random.randint(150,250)):
		tim.color(random_colour())
		tim.forward(30)
		tim.setheading(random.choice(direction))

def draw_spirograph(size_of_gap):
	for n in range(int(360/size_of_gap)):
		tim.speed(0)
		tim.color(random_colour())		
		tim.circle(100)	
		tim.setheading(tim.heading() + size_of_gap)


def dot():					
	tim.fillcolor(random_colour())
	tim.speed(0)
	tim.hideturtle()
	tim.begin_fill()
	tim.circle(10)
	tim.end_fill()
	
def damien_heist():
	tim.penup()
	tim.teleport(-212.13,-212.13)
	y = -212.13
	for row in range(10):		
		for col  in range(10):
			dot()
			tim.forward(50)
		y += 50
		tim.goto(-212.13,y)	
			
#shapes()
#dashed_move()
#random_walk()
#draw_spirograph(5)
damien_heist()
screen = turtle.Screen()
screen.exitonclick()