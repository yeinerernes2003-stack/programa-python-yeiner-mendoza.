# Datos iniciales de los empleados
DATOS_EMPLEADOS = [
    {"nombre": "Ana García", "horas": 160, "tarifa": 15.5},
    {"nombre": "Luis Pérez", "horas": 150, "tarifa": 18.0}, # CORREGIDO: se quitó las comillas a 150
    {"nombre": "Marta López", "horas": 165, "tarifa": 12.0}
]
TASA_DESCUENTO = 0.15

def calcular_bruto(h, t):
    """Calcula el salario bruto multiplicando horas por tarifa."""
    return h * t  # CORREGIDO: se quitó el + " Bruto"

def calcular_neto(salario_bruto):
    """Calcula el salario neto aplicando el descuento."""
    descuento = salario_bruto * TASA_DESCUENTO # CORREGIDO: se llamó a la variable correcta
    return salario_bruto - descuento

def generar_informe(lista_empleados):
    """Genera el informe final iterando la lista de empleados."""
    for empleado in lista_empleados: # CORREGIDO: nombre de variable en minúscula
        
        nombre = empleado['nombre'] # CORREGIDO: la llave correcta es 'nombre'
        horas = empleado['horas']
        tarifa = empleado['tarifa']

        salario_bruto = calcular_bruto(horas, tarifa)
        salario_neto = calcular_neto(salario_bruto) # CORREGIDO: se pasa el valor, no el diccionario

        print(f"Informe de {nombre}: Salario Neto: ${salario_neto:.2f}")

generar_informe(DATOS_EMPLEADOS)
