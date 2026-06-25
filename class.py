class Temp:
    def __init__(self):
        print("temp constructor")
    def info(self):
        print("Temp")
class A(Temp):
    def __init__(self):
        print("A constructor")
    def info(self):
        print("A")
        super().info()
class B(Temp):
    def __init__(self):
        print("B constructor")
    def info(self):
        print("B")
        super().info()
class C(A, B):
    def __init__(self):
        print("C constructor")
    def info(self):
        print("C")
        super().info()

C = C()
C.info()