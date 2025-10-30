# LSP - Liskov Substitution Principle

class Shape:
    def get_area(self):
        raise NotImplementedError


class Rectangle(Shape):
    def __init__(self, w, h):
        self.w = w
        self.h = h

    def get_area(self):
        return self.w * self.h


class Square(Shape):
    def __init__(self, s):
        self.s = s

    def get_area(self):
        return self.s * self.s


if __name__ == '__main__':
    shapes = [Rectangle(5, 10), Square(6)]
    for s in shapes:
        print('Area =', s.get_area())

