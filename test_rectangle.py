from rectangle import Rectangle

rect = Rectangle(5, 10)
print(rect.aire())

try:
    rect.aire(-1)
except ValueError as e:
    print(e)