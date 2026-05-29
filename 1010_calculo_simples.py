# Beecrowd 1010 - Cálculo Simples

linha1 = input().split()
codigo1 = int(linha1[0])
quantidade1 = int(linha1[1])
preco1 = float(linha1[2])

linha2 = input().split()
codigo2 = int(linha2[0])
quantidade2 = int(linha2[1])
preco2 = float(linha2[2])

total = (quantidade1 * preco1) + (quantidade2 * preco2)

print(f"VALOR A PAGAR: R$ {total:.2f}")
