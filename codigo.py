import random

x_correto = random.randint(1, 5)
y_correto = random.randint(1, 5)
vidas = 3

pista_1 = x_correto + y_correto
pista_2 = (2 * x_correto) - y_correto

print("⚓" * 20)
print("   🎯 BATALHA NAVAL: SISTEMA LINEAR 🎯   ")
print("⚓" * 20)
print("\nO navio inimigo está oculto no quadrante (X, Y).")
print("Descubra a posição decifrando as equações de radar:")
print(f"  📈  Pista 1: X + Y = {pista_1}")
print(f"  📉  Pista 2: 2X - Y = {pista_2}")
print("-" * 50)

while vidas > 0:
    print(f"\n❤️ Vidas restantes: {vidas}")
    try:
        tiro_x = int(input("👉 Digite a coordenada X (1 a 5): "))
        tiro_y = int(input("👉 Digite a coordenada Y (1 a 5): "))
        
        if tiro_x == x_correto and tiro_y == y_correto:
            print("\n" + "🎉" * 15)
            print("💥 FOGO EM CHEIO! O navio pirata foi afundado!")
            print(f"🏆 Você venceu com {vidas} vidas restantes no alvo ({x_correto}, {y_correto})!")
            print("🎉" * 15)
            break
        else:
            vidas -= 1
            print("\n💦 ÁGUA! O disparo errou o alvo.")
            
            if vidas > 0:
                if tiro_x != x_correto:
                    print(f"📡 Radar: A coordenada X digitada ({tiro_x}) está {'ALTA' if tiro_x > x_correto else 'BAIXA'}.")
                if tiro_y != y_correto:
                    print(f"📡 Radar: A coordenada Y digitada ({tiro_y}) está {'ALTA' if tiro_y > y_correto else 'BAIXA'}.")
                print("-" * 30)

    except ValueError:
        print("\n⚠️ Erro: Digite apenas números inteiros!")
        print("-" * 30)

if vidas == 0:
    print("\n" + "💀" * 15)
    print("GAME OVER! Suas vidas acabaram e os piratas destruíram sua frota!")
    print(f"💡 A resposta correta era: X = {x_correto} e Y = {y_correto}")
    print("💀" * 15)