# Beecrowd 1009 - Salário com Bônus

nome = input()
salario_fixo = float(input())
vendas_total = float(input())

comissao = vendas_total * 0.15
total_receber = salario_fixo + comissao

print(f"TOTAL = R$ {total_receber:.2f}")
