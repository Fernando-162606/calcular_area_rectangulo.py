def calcular_area_rectangulo(base, altura):
    area = base * altura
    return area 
print("--- Calculadora de Area de rectangulos --- ")
b = float(input("Ingresar la base del rectangulo: "))
a = float(input("Ingresar la altura del rectangulo: "))
resultado = calcular_area_rectangulo(b, a)
print(f"el area del rectangulo es {resultado}")