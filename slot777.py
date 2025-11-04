# -*- coding: utf-8 -*-
"""
Caça-níquel 777 🎰

Regras de pagamento:
  7️⃣7️⃣7️⃣  -> x100 (JACKPOT)
  💎💎💎   -> x50
  🔔🔔🔔   -> x20
  ⭐⭐⭐    -> x15
  🍇🍇🍇   -> x10
  🍋🍋🍋   -> x5
  🍒🍒🍒   -> x3
  Qualquer par -> x2
"""

import random
import sys
import time
from collections import Counter

# -----------------------------
# Configuração
# -----------------------------
SYMBOLS = ["🍒", "🍋", "🍇", "⭐", "🔔", "💎", "7️⃣"]

PAYOUTS = [
    (("7️⃣", "7️⃣", "7️⃣"), 100, "🎉 JACKPOT 777 🎉"),
    (("💎", "💎", "💎"), 50, "💎 TRÊS DIAMANTES 💎"),
    (("🔔", "🔔", "🔔"), 20, "🔔 TRÊS SINOS 🔔"),
    (("⭐", "⭐", "⭐"), 15, "⭐⭐⭐ TRÊS ESTRELAS ⭐⭐⭐"),
    (("🍇", "🍇", "🍇"), 10, "🍇🍇🍇 TRÊS UVAS 🍇🍇🍇"),
    (("🍋", "🍋", "🍋"), 5, "🍋🍋🍋 TRÊS LIMÕES 🍋🍋🍋"),
    (("🍒", "🍒", "🍒"), 3, "🍒🍒🍒 TRÊS CEREJAS 🍒🍒🍒"),
    ("any_pair", 2, "🔁 PARZINHO 🔁"),
]

SPIN_SPEED = 0.05
SEPARATOR = "—" * 50


# -----------------------------
# Funções auxiliares
# -----------------------------
def clear_line():
    sys.stdout.write("\r" + " " * 80 + "\r")
    sys.stdout.flush()


def spin_reel(frames=20, slow_tail=8):
    """Anima um único rolo e retorna o símbolo final."""
    result = None
    for i in range(frames):
        result = random.choice(SYMBOLS)
        clear_line()
        sys.stdout.write("[" + result + "]")
        sys.stdout.flush()
        time.sleep(SPIN_SPEED)
    # desaceleração final
    for t in range(slow_tail):
        result = random.choice(SYMBOLS)
        clear_line()
        sys.stdout.write("[" + result + "]")
        sys.stdout.flush()
        time.sleep(SPIN_SPEED * (1.5 + t * 0.2))
    return result


def spin_three():
    """Anima os 3 rolos como slot machine."""
    reels = [None, None, None]

    # rolo 1
    reels[0] = spin_reel()
    clear_line()
    sys.stdout.write(f"[{reels[0]}] [ ] [ ]")
    sys.stdout.flush()
    time.sleep(0.3)

    # rolo 2
    reels[1] = spin_reel()
    clear_line()
    sys.stdout.write(f"[{reels[0]}] [{reels[1]}] [ ]")
    sys.stdout.flush()
    time.sleep(0.3)

    # rolo 3
    reels[2] = spin_reel()
    clear_line()
    print(f"[{reels[0]}] [{reels[1]}] [{reels[2]}]")

    return tuple(reels)


def evaluate(result, bet):
    """Avalia o resultado e retorna o prêmio."""
    r1, r2, r3 = result
    for pattern, mult, msg in PAYOUTS:
        if pattern == "any_pair":
            counts = Counter(result)
            if any(c == 2 for c in counts.values()):
                return bet * mult, msg
        else:
            if (r1, r2, r3) == pattern:
                return bet * mult, msg
    return 0, "Sem prêmio, tente de novo!"


def ask_bet(balance):
    """Pergunta a aposta do jogador."""
    while True:
        raw = input(f"Aposta (saldo {balance}, 'q' p/ sair): ").strip().lower()
        if raw == "q":
            return None
        if raw.isdigit():
            val = int(raw)
            if val <= 0:
                print("Aposta deve ser maior que 0.")
                continue
            if val > balance:
                print("Saldo insuficiente.")
                continue
            return val
        print("Entrada inválida.")


# -----------------------------
# Loop principal
# -----------------------------
def main():
    balance = 500
    print("🎰 Bem-vindo ao Caça-níquel 777! 🎰")
    print("Use 'q' para sair a qualquer momento.")
    while True:
        print(SEPARATOR)
        bet = ask_bet(balance)
        if bet is None:
            print("Obrigado por jogar! 👋")
            break
        print("Girando...")
        result = spin_three()
        prize, msg = evaluate(result, bet)
        if prize > 0:
            balance += prize
            print(f"{msg} Você ganhou {prize}! ✅")
        else:
            balance -= bet
            print(f"{msg} Você perdeu {bet}. ❌")
        if balance <= 0:
            print("Seu saldo zerou! 💸 Receba bônus de 100 para continuar.")
            balance = 100


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        clear_line()
        print("\nEncerrado pelo usuário.")
