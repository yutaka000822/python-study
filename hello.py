# クラス：データと処理をまとめたもの
class Monster:
    def __init__(self, name, hp, attack):
        self.name = name
        self.hp = hp
        self.attack = attack

    def take_damage(self, damage):
        self.hp = self.hp - damage
        print(self.name, "が", damage, "ダメージを受けた！残りHP:", self.hp)

    def is_alive(self):
        return self.hp > 0

# モンスターを作る
oni = Monster("鬼", 35, 10)
tengu = Monster("天狗", 25, 12)

# 攻撃する
oni.take_damage(8)
oni.take_damage(8)
oni.take_damage(8)

print(oni.name, "は生きている？", oni.is_alive())

tengu.take_damage(30)
print(tengu.name, "は生きている？", tengu.is_alive())