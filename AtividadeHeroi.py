import random

# --- Classes base ---
class Personagem:
    def __init__(self, nome, vida, ataque, defesa):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque
        self.defesa = defesa

    def atacar(self, inimigo):
        dano = self.ataque - inimigo.defesa
        dano = max(dano, 0)
        inimigo.vida -= dano
        print(f"{self.nome} atacou {inimigo.nome} causando {dano} de dano!")

    def esta_vivo(self):
        return self.vida > 0

    def __str__(self):
        return f"{self.nome} | Vida: {self.vida}, Atq: {self.ataque}, Def: {self.defesa}"


# --- Jogadores com override ---
class Player(Personagem):
    def __init__(self, nome, vida, ataque, defesa, nivel=1):
        super().__init__(nome, vida, ataque, defesa)
        self.nivel = nivel


class Guerreiro(Player):
    def __init__(self, nome):
        super().__init__(nome, vida=70, ataque=12, defesa=8)

    def atacar(self, inimigo):  # Override
        dano = (self.ataque * 1.5) - inimigo.defesa
        dano = max(int(dano), 0)
        inimigo.vida -= dano
        print(f"{self.nome} (Guerreiro) usou golpe poderoso em {inimigo.nome} causando {dano} de dano!")


class Arqueiro(Player):
    def __init__(self, nome):
        super().__init__(nome, vida=50, ataque=15, defesa=4)

    def atacar(self, inimigo):  # Override
        critico = random.random() < 0.3
        dano = self.ataque - inimigo.defesa
        if critico:
            dano *= 2
            print(f"{self.nome} (Arqueiro) acertou um CRÍTICO!")
        dano = max(int(dano), 0)
        inimigo.vida -= dano
        print(f"{self.nome} atacou {inimigo.nome} causando {dano} de dano!")


class Mago(Player):
    def __init__(self, nome):
        super().__init__(nome, vida=40, ataque=18, defesa=3)

    def atacar(self, inimigo):  # Override
        dano = self.ataque * 2
        inimigo.vida -= dano
        print(f"{self.nome} (Mago) lançou uma magia em {inimigo.nome} causando {dano} de dano!")


# --- Inimigos ---
class Goblin(Personagem):
    def __init__(self):
        super().__init__("Goblin", vida=30, ataque=8, defesa=3)


class Orc(Personagem):
    def __init__(self):
        super().__init__("Orc", vida=60, ataque=12, defesa=6)


class Dragao(Personagem):
    def __init__(self):
        super().__init__("Dragão", vida=120, ataque=20, defesa=10)


# --- Duelo 1x1 com vida a cada rodada ---
def duelo(heroi, inimigo):
    print("\n===================================")
    print(f"🔰 Duelo: {heroi.nome} vs {inimigo.nome}")
    print("===================================\n")

    turno_do_heroi = random.choice([True, False])
    print(f"🎲 Iniciativa: {'Herói ataca primeiro!' if turno_do_heroi else 'Inimigo ataca primeiro!'}\n")

    rodada = 1
    while heroi.esta_vivo() and inimigo.esta_vivo():
        print(f"\n--- Rodada {rodada} ---")
        print(f"{heroi.nome} | Vida: {heroi.vida}")
        print(f"{inimigo.nome} | Vida: {inimigo.vida}\n")

        if turno_do_heroi:
            heroi.atacar(inimigo)
        else:
            inimigo.atacar(heroi)

        turno_do_heroi = not turno_do_heroi
        rodada += 1
        input("Pressione ENTER para continuar...\n")

    if heroi.esta_vivo():
        print(f"\n✅ {heroi.nome} venceu o duelo!\n")
        return "heroi"
    else:
        print(f"\n☠️ {heroi.nome} foi derrotado por {inimigo.nome}...\n")
        return "inimigo"


# --- Batalha completa ---
if __name__ == "__main__":
    herois = [Guerreiro("Thorin"), Arqueiro("Legolas"), Mago("Gandalf")]
    inimigos = [Goblin(), Orc(), Dragao()]

    print("\n=== 💥 INÍCIO DA BATALHA FINAL 💥 ===\n")

    while herois and inimigos:
        heroi = herois[0]
        inimigo = inimigos[0]

        resultado = duelo(heroi, inimigo)

        if resultado == "heroi":
            inimigos.pop(0)
        else:
            herois.pop(0)

    print("\n=== 🧾 RESULTADO FINAL ===")

    print("\n🛡️ Heróis sobreviventes:")
    for h in herois:
        print(f"→ {h}")

    print("\n👹 Inimigos sobreviventes:")
    for i in inimigos:
        print(f"→ {i}")
