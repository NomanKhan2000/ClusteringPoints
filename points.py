# Getting Points from user mouse clicks using turtle
import turtle
points = []
turtle.setworldcoordinates(0, 0, 400, 400)
# turtle.setworldcoordinates(-200, -200, 200, 200)
t = turtle.Turtle()
t.speed("fastest")
t.hideturtle()
t.color("")
def get_mouse_click_coor(x, y):
    points.append((x, y))
    t.setposition(x, y)
    t.dot(5,"black")

t.screen.onclick(get_mouse_click_coor)
t.screen.mainloop()

# # Exporting Points to a csv
# with open("points.csv","a") as f:
#     for x, y in points:
#         f.write(f"{x},{y}\n")

# Serializing the points into a pickle file for future use.
import pickle
with open("points.pickle", "wb") as pl:
    pickle.dump(points, pl)
