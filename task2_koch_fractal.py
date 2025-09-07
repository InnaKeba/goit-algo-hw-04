"""Task2: Рекурсія для створення фракталу «сніжинка Коха» за умови, що користувач повинен мати можливість
вказати рівень рекурсії"""

import turtle
import argparse

def koch_curve(t, length, level):
    if level == 0:
        t.forward(length)
    else:
        length /= 3.0
        koch_curve(t, length, level - 1)
        t.left(60)
        koch_curve(t, length, level - 1)
        t.right(120)
        koch_curve(t, length, level - 1)
        t.left(60)
        koch_curve(t, length, level - 1)

def draw_snowflake(level):
    screen = turtle.Screen()
    screen.title(f"Koch Snowflake - Recursion Level {level}")
    screen.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-150, 90)
    t.pendown()

    for _ in range(3):
        koch_curve(t, 300, level)
        t.right(120)

    t.hideturtle()
    screen.mainloop()

def parse_arguments():
    parser = argparse.ArgumentParser(description="Draw Koch Snowflake with specified recursion level.")
    parser.add_argument("level", type=int, help="Recursion level (e.g., 0–6)")
    return parser.parse_args()

def main():
    args = parse_arguments()
    draw_snowflake(args.level)

if __name__ == "__main__":
    main()

# To run the script, use the command line:
# python task2_koch_fractal.py <level> 
# python task2_koch_fractal.py 3