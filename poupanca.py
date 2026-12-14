import math

# Premissas (dezembro de 2026)
SELIC_ANUAL = 0.1375                             # Selic definida pelo Copom em 09/12/2026
TAXA_MENSAL = (1 + SELIC_ANUAL) ** (1 / 12) - 1  # taxa equivalente por mês
ALIQUOTA_IR = 0.225                              # IR mais alto (até 180 dias), por segurança
CUSTODIA_ANUAL = 0.002                           # 0,20% ao ano cobrado pela B3...
ISENCAO_CUSTODIA = 10000                         # ...só sobre o que passar de R$ 10 mil
LIMITE_MESES = 600                               # para de simular depois de 50 anos


def calcular_meses(meta, valor_inicial, valor_por_mes):
    """Meses até a meta guardando o dinheiro parado, sem render."""
    if valor_inicial >= meta:
        return 0
    if valor_por_mes <= 0:
        return None
    falta = meta - valor_inicial
    return math.ceil(falta / valor_por_mes)


def calcular_meses_investindo(meta, valor_inicial, valor_por_mes):
    """Simula, mês a mês, o dinheiro aplicado no Tesouro Selic.

    Devolve dois valores: os meses até a meta e o saldo líquido
    (já descontado o IR). Se não chegar na meta, devolve None, None.
    """
    saldo = valor_inicial
    total_depositado = valor_inicial
    liquido = valor_inicial
    meses = 0

    while liquido < meta:
        if meses >= LIMITE_MESES:
            return None, None
        meses += 1
        saldo = saldo * (1 + TAXA_MENSAL)                     # rendimento do mês
        excedente = max(0, saldo - ISENCAO_CUSTODIA)
        saldo = saldo - excedente * CUSTODIA_ANUAL / 12       # custódia da B3
        saldo = saldo + valor_por_mes                         # depósito do mês
        total_depositado = total_depositado + valor_por_mes
        lucro = saldo - total_depositado
        liquido = saldo - lucro * ALIQUOTA_IR                 # quanto sobra se resgatar

    return meses, liquido


def mostrar_resultado(nome, meta, valor_inicial, valor_por_mes):
    """Compara guardar parado com investir no Tesouro Selic."""
    print(f"\n{nome}")

    meses_parado = calcular_meses(meta, valor_inicial, valor_por_mes)
    if meses_parado == 0:
        print("  Meta atingida!")
        return
    if meses_parado is None:
        print("  Parado: nunca chega (precisa guardar algum valor por mês).")
    else:
        print(f"  Parado:         {meses_parado} meses")

    meses_tesouro, liquido = calcular_meses_investindo(meta, valor_inicial, valor_por_mes)
    if meses_tesouro is None:
        print("  Tesouro Selic: não chega na meta em 50 anos.")
    else:
        rendimento = liquido - (valor_inicial + valor_por_mes * meses_tesouro)
        print(f"  Tesouro Selic:  {meses_tesouro} meses "
              f"(saldo líquido R$ {liquido:.2f}, rendeu R$ {rendimento:.2f})")


print("--- Viagem ---")
meta_viagem = float(input("Quantos reais custa a viagem? "))
guardado_viagem = float(input("Quantos reais você já tem para a viagem? "))
mensal_viagem = float(input("Quanto você guardará por mês para a viagem? "))

print("--- Computador ---")
meta_computador = float(input("Quantos reais custa o computador? "))
guardado_computador = float(input("Quantos reais você já tem para o computador? "))
mensal_computador = float(input("Quanto você guardará por mês para o computador? "))

mostrar_resultado("Viagem", meta_viagem, guardado_viagem, mensal_viagem)
mostrar_resultado("Computador", meta_computador, guardado_computador, mensal_computador)