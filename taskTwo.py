import turtle

def koch_curve(t, length, depth):
    if depth == 0:
        t.forward(length)
    else:
        length /= 3
        koch_curve(t, length, depth - 1)
        t.left(60)
        koch_curve(t, length, depth - 1)
        t.right(120)
        koch_curve(t, length, depth - 1)
        t.left(60)
        koch_curve(t, length, depth - 1)

def draw_snowflake(depth):
    screen = turtle.Screen()
    t = turtle.Turtle()
    t.speed(0)
    
    length = 300
    t.penup()
    t.goto(-length/2, length/3)
    t.pendown()
    
    for _ in range(3):
        koch_curve(t, length, depth)
        t.right(120)
    
    screen.mainloop()

if __name__ == "__main__":
    level = int(input("Enter recursion level: "))
    draw_snowflake(level)