# Beecrowd 1020 - Idade em Dias

dias_totais = int(input())

anos = dias_totais // 365
resto_dias = dias_totais % 365

meses = resto_dias // 30
dias = resto_dias % 30

print(f"{anos} ano(s)")
print(f"{meses} mes(es)")
print(f"{dias} dia(s)")
