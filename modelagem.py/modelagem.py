# =========================
# EX01 — Transporte
# =========================

estado = int(input("Estado de origem (1 a 5): "))
peso_ton = float(input("Peso da carga (toneladas): "))
codigo = int(input("Código da carga (10 a 40): "))

peso_kg = peso_ton * 1000

if 10 <= codigo <= 20:
    preco_kg = 100
elif 21 <= codigo <= 30:
    preco_kg = 250
else:
    preco_kg = 340

preco = peso_kg * preco_kg

if estado == 1:
    imposto = preco * 0.35
elif estado == 2:
    imposto = preco * 0.25
elif estado == 3:
    imposto = preco * 0.15
elif estado == 4:
    imposto = preco * 0.05
else:
    imposto = 0

total = preco + imposto

print("\n--- RESULTADO ---")
print("Peso em kg:", peso_kg)
print("Preço:", preco)
print("Imposto:", imposto)
print("Total:", total)


# =========================
# EX02 — Triângulo
# =========================

a = float(input("\nLado A: "))
b = float(input("Lado B: "))
c = float(input("Lado C: "))

if a < b:
    a, b = b, a
if a < c:
    a, c = c, a
if b < c:
    b, c = c, b

if a >= b + c:
    print("NAO FORMA TRIANGULO")
else:
    if a**2 == b**2 + c**2:
        print("TRIANGULO RETANGULO")
    elif a**2 > b**2 + c**2:
        print("TRIANGULO OBTUSANGULO")
    else:
        print("TRIANGULO ACUTANGULO")

    if a == b == c:
        print("TRIANGULO EQUILATERO")
    elif a == b or a == c or b == c:
        print("TRIANGULO ISOSCELES")


# =========================
# EX03 — Média do semestre
# =========================

cp1 = float(input("\nCP1: "))
cp2 = float(input("CP2: "))
cp3 = float(input("CP3: "))
sp1 = float(input("SP1: "))
sp2 = float(input("SP2: "))
gs = float(input("GS: "))

menor = cp1
if cp2 < menor:
    menor = cp2
if cp3 < menor:
    menor = cp3

soma_cp = cp1 + cp2 + cp3 - menor

media = ((soma_cp + sp1 + sp2) / 4) * 0.4 + gs * 0.6
media_peso = media * 0.4

print("\n--- RESULTADO ---")
print("Media:", round(media, 1))
print("Media com peso:", round(media_peso, 1))


# =========================
# EX04 — Sistema de RH
# =========================

def calcular_horas_extras(salario, horas):
    return salario * 0.015 * horas

def calcular_descontos_faltas(salario, faltas):
    return salario * 0.02 * faltas

def calcular_bonus(cargo, bonus):
    if bonus == 's':
        if cargo == 1:
            return 1000
        elif cargo == 2:
            return 500
        elif cargo == 3:
            return 300
        else:
            return 100
    return 0

nome = input("\nNome: ")
cargo = int(input("Cargo (1-4): "))
salario = float(input("Salario: "))
horas = float(input("Horas extras: "))
faltas = int(input("Faltas: "))
bonus = input("Recebeu bonus (s/n): ").lower()

extra = calcular_horas_extras(salario, horas)
desconto = calcular_descontos_faltas(salario, faltas)
bon = calcular_bonus(cargo, bonus)

bruto = salario
acrescimos = extra + bon
final = bruto + acrescimos - desconto

print("\n--- RESULTADO ---")
print("Salario bruto:", bruto)
print("Acrescimos:", acrescimos)
print("Descontos:", desconto)
print("Salario final:", final)


# =========================
# EX05 — Financiamento
# =========================

def pode_aprovar(idade, renda, valor):
    return idade > 18 and valor <= renda * 20

def definir_taxa(parcelas):
    if parcelas <= 6:
        return 0.05
    elif parcelas <= 12:
        return 0.08
    else:
        return 0.10

def calcular_parcela(valor, taxa, n):
    return valor * (taxa * (1 + taxa)**n) / ((1 + taxa)**n - 1)

def calcular_total(parcela, n):
    return parcela * n

def calcular_juros(total, valor):
    return total - valor

nome = input("\nNome: ")
idade = int(input("Idade: "))
renda = float(input("Renda: "))
valor = float(input("Valor emprestimo: "))
parcelas = int(input("Parcelas (3-24): "))

if parcelas < 3 or parcelas > 24:
    print("Quantidade de parcelas inválida")
elif pode_aprovar(idade, renda, valor):
    taxa = definir_taxa(parcelas)
    parcela = calcular_parcela(valor, taxa, parcelas)
    total = calcular_total(parcela, parcelas)
    juros = calcular_juros(total, valor)

    print("\n--- RESULTADO ---")
    print("APROVADO")
    print("Cliente:", nome)
    print("Valor:", valor)
    print("Taxa:", taxa)
    print("Parcela:", round(parcela, 2))
    print("Total pago:", round(total, 2))
    print("Juros:", round(juros, 2))
else:
    print("EMPRESTIMO NEGADO")