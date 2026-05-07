class Masala:
    def __init__(self, qiymat):
        self.qiymat = qiymat

    def __bool__(self):
        return self.qiymat

masala = Masala(5)
print(bool(masala))  # Natija: True
print(bool(Masala(0)))  # Natija: False
