import math

meta = float(input("Quantos reais você quer guardar? "))
valor_inicial = float(input("Quantos reais você tem guardado? "))
valor_por_mes = float(input("Quantos reais você guardará por mês? "))

if valor_inicial >= meta:
    print("Meta atingida! Você já tem o valor.")
elif valor_por_mes <= 0:
    print("Para chegar na meta, você precisa guardar algum valor por mês.")
else:
    falta = meta - valor_inicial
    meses_ate_meta = math.ceil(falta / valor_por_mes)
    print(f"Faltam R$ {falta:.2f}.")
    print(f"Você atinge a meta em {meses_ate_meta} meses.")