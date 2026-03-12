#..
SEGURIDAD_SOCIAL = 0.0591   # en este se calcula el  5.91%
ISR = 0.15                  # aqui el  15%
BONIFICACION = 0.10         #  y aqui el 10%

# Solicitar datos al usuario
sueldo_bruto = float(input("Ingrese el sueldo bruto del empleado: "))
otros_descuentos = float(input("Ingrese otros descuentos: "))

# Validación
if sueldo_bruto <= 0:
    print("Error: El sueldo bruto debe ser mayor que 0")
else:

    
    descuento_tss = sueldo_bruto * SEGURIDAD_SOCIAL

   
    descuento_isr = sueldo_bruto * ISR

    
    bonificacion = sueldo_bruto * BONIFICACION

    
    total_descuentos = descuento_tss + descuento_isr + otros_descuentos


    sueldo_neto = sueldo_bruto - total_descuentos + bonificacion

   
    print("\n----- RESULTADOS -----")
    print("Sueldo Bruto: RD$", sueldo_bruto)
    print("Descuento Seguridad Social: RD$", descuento_tss)
    print("Retención ISR: RD$", descuento_isr)
    print("Otros Descuentos: RD$", otros_descuentos)
    print("Bonificación: RD$", bonificacion)
    print("Sueldo Neto: RD$", sueldo_neto)