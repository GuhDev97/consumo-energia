# Consumo de Energia inteligente

print("=" * 40)
print("CALCULADORA DE CONSUMO DE ENERGIA")
print("=" * 40)

#Entrada de dados

aparelho = input("Nome do aparelho: ")
potencia = float(input("Potência (em Watts): "))
horas = float(input("Horas de uso por dia: "))

#Calculo do consumo
#Formuala: (potencia * horas * 30 dias) / 1000

consumo = (potencia * horas * 30) / 1000

#calculo do custo adicional

custo = consumo * 0.75

#Resultado

print("=" * 40)
print("RESULTADO")
print("-" * 40)
print(f"Aparelho: {aparelho}")
print(f"Consumo: {consumo:.2f} kwh/mês")
print(f"Custo estimado: R$ {custo:.2f}")
print("-" * 40)