# import colorgram

# rgb_colors = []
# colors = colorgram.extract('hirst.jpg', 30)

# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     new_color = (r,g,b)
#     rgb_colors.append(new_color)

# print(rgb_colors)

import turtle as t
import random

color_list = [(230, 224, 217), (231, 206, 88), (215, 227, 216), (226, 147, 83), (122, 167, 185), (231, 221, 223), (208, 222, 229), (156, 15, 22), (35, 109, 155), (228, 84, 50), (128, 175, 145), (194, 66, 32), (36, 126, 51), (10, 96, 39), (168, 23, 18), (183, 186, 29), (14, 42, 75), (18, 63, 42), (137, 81, 94), (90, 16, 24), (242, 201, 5), (53, 164, 78), (41, 28, 25), (174, 137, 149), (8, 66, 133), (233, 170, 161), (53, 148, 192), (207, 71, 75), (77, 135, 183), (168, 207, 172)]



tom = t.Turtle()
screen = t.Screen()

screen.colormode(255)
tom.hideturtle()
tom.speed('fastest')
tom.penup()
tom.setheading(225)
# tom.color('white')
tom.forward(300)
tom.setheading(0)
no_of_dots = 100

for dot_count in range(1,no_of_dots+1):
    tom.dot(20,random.choice(color_list))
    tom.forward(50)

    if dot_count % 10 == 0:
        tom.setheading(90)
        tom.forward(50)
        tom.setheading(180)
        tom.forward(500)
        tom.setheading(0)

screen.exitonclick()







