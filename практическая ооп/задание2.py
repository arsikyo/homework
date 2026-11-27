class Monster:
    def __init__(self, name='Неизвестная тварь', hp=100, dmg=10):
        self.name = name
        self.hp = hp
        self.dmg = dmg
        print(f'Монстр: {self.name}\nHP: {self.hp}\nDMG: {self.dmg}\n')

print(f'Введите имя обоих монстров, количество их HP и их DMG в одну строку.\nСначала все атрибуты первого монстра, затем второго.')
a, b, c, d, e, f = map(str, input().split())
b, c, e, f = map(int, (b, c, e, f))
u = Monster(a, b, c)
i = Monster(d, e, f)
