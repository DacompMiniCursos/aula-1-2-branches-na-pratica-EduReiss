def soma(a,b):
    Somar = a + b
    return Somar

a = int(input("Digite o primeiro número: "))
b = int(input("Digite o segundo número: "))
resultado = soma(a, b)
print(f"A soma de {a} e {b} é {resultado}")

def multiplicacao(c,d):
    Multiplicar = c * d
    return Multiplicar

c = int(input("Digite o primeiro número: "))
d = int(input("Digite o segundo número: "))
resultado_multiplicacao = multiplicacao(c, d)
print(f"A multiplicação de {c} e {d} é {resultado_multiplicacao}")

def divisao(e,f):
    Dividir = e / f
    return Dividir
e = int(input("Digite o primeiro número: "))
f = int(input("Digite o segundo número: "))
resultado_divisao = divisao(e, f)
print(f"A divisão de {e} e {f} é {resultado_divisao}")