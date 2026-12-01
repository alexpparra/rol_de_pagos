import json
from datetime import datetime

def leer_datos():
    with open("datos.json", "r") as archivo:
        datos = json.load(archivo)
    return datos

def leer_iess():
    with open("IESS.json", "r") as archivo:
        iess = json.load(archivo)
    return iess

def guardar_datos(datos):
    with open("datos.json", "w") as archivo:
        json.dump(datos, archivo, indent=4)

def main():
    print("Andes S.A.")
    print("Rol de Pagos")

    datos = leer_datos()
    IESS = leer_iess()

    num_cedula = input("Porfavor ingrese el número de cédula del colaborador: ")

    if num_cedula in datos:

        print("Bienvenido")

        salario_horas = datos[num_cedula]["perfil_de_ingreso"]["salario"] / 240
        salario_dias = datos[num_cedula]["perfil_de_ingreso"]["salario"] / 30

        fecha_de_pago = input("Por favor ingrese la fecha de pago: ")
        fecha_de_pago_form = datetime.strptime(fecha_de_pago, "%d/%m/%Y")
        datos[num_cedula][fecha_de_pago] = {}

        #calculo de la antiguedad del colaborador
        antiguedad = fecha_de_pago_form.year - (datetime.strptime(datos[num_cedula]["perfil_de_ingreso"]["fecha_ingreso"], "%d/%m/%Y")).year

        dias_inj = input("Cuantos días injustificados tuvo este mes: ")
        if dias_inj != "":
            dias_injustificados = int(dias_inj)
            dias_inj = datos[num_cedula][fecha_de_pago]["dias_injustificados"] = dias_injustificados * salario_dias * 2
        else:
            dias_inj = datos[num_cedula][fecha_de_pago]["dias_injustificados"] = 0

        #calculo del salario total, descontando los dias injustificados
        salario_t = datos[num_cedula]["perfil_de_ingreso"]["salario"] - datos[num_cedula][fecha_de_pago]["dias_injustificados"]

        horas_extra = input("Cuantas horas extra hizo: ")
        if horas_extra != "":
            horas_extra = float(horas_extra)
            horas_extra = datos[num_cedula][fecha_de_pago]["horas_extraordinarias"] = horas_extra * salario_horas * 2
        else:
            horas_extra = datos[num_cedula][fecha_de_pago]["horas_extraordinarias"] = 0
        
        horas_suple = input("Cuantas horas suplementarias hizo: ")
        if horas_suple != "": 
            horas_suple = float(horas_suple)
            horas_suple = datos[num_cedula][fecha_de_pago]["horas_suplementarias"] = horas_suple * salario_horas * 1.5
        else:
            horas_suple = datos[num_cedula][fecha_de_pago]["horas_suplementarias"] = 0

        horas_noct = input("Cuantas horas nocturnas hizo: ")
        if horas_noct != "":
            horas_noct = float(horas_noct)
            horas_noct = datos[num_cedula][fecha_de_pago]["horas_nocturnas"] = horas_noct * salario_horas * 1.25
        else:
            horas_noct = datos[num_cedula][fecha_de_pago]["horas_nocturnas"] = 0

        comisiones = input("Comisiones: ")
        if comisiones != "":
            comisiones = float(comisiones)
            comisiones = datos[num_cedula][fecha_de_pago]["comisiones"] = comisiones
        else:
            comisiones = datos[num_cedula][fecha_de_pago]["comisiones"] = 0

        #calculo del fondo de reserva
        if antiguedad > 0:
            fondo_reserva = (salario_t + horas_extra + horas_suple + horas_noct + comisiones) / 12
            fondo_reserva = datos[num_cedula][fecha_de_pago]["fondo_de_reserva"] = fondo_reserva

        #calculo del aporte personal del IESS
        aporte_personal_iess = (salario_t + horas_extra + horas_suple + horas_noct + comisiones) * IESS["base_imponible_empleado"]
        aporte_personal_iess = datos[num_cedula][fecha_de_pago]["aporte_personal_iess"] = aporte_personal_iess

        #calculo del aporte patronal del IESS
        aporte_patronal_iess = (salario_t + horas_extra + horas_suple + horas_noct + comisiones) * IESS["base_imponible_empleador"]
        aporte_patronal_iess = datos[num_cedula][fecha_de_pago]["aporte_patronal_iess"] = aporte_patronal_iess

        #prestamo quirografario
        ultima_clave = list(datos[num_cedula].keys())[-1]
        if ultima_clave != "perfil_de_ingreso" and "prestamo_quirografario" in datos[num_cedula][ultima_clave]:
            monto = datos[num_cedula][ultima_clave]["prestamo_quirografario"]["monto"]
            plazo = datos[num_cedula][ultima_clave]["prestamo_quirografario"]["plazo"]
            if monto != 0 and plazo != 0:
                abono_prestamo_quirografario = monto / plazo
                print(abono_prestamo_quirografario)
                monto = monto - abono_prestamo_quirografario
                datos[num_cedula][fecha_de_pago]["prestamo_quirografario"]["monto"] = monto
                plazo = plazo - 1
                datos[num_cedula][fecha_de_pago]["prestamo_quirografario"]["plazo"] = plazo
            else:
                abono_prestamo_quirografario = 0

        else:
            prestamo_quirografario = input("Pidio un prestamo quirografario (S / N): ").lower()
            if prestamo_quirografario == "s":
                datos[num_cedula][fecha_de_pago]["prestamo_quirografario"] = {}
                monto = float(input("Cuánto: $"))
                datos[num_cedula][fecha_de_pago]["prestamo_quirografario"]["monto"] = monto
                plazo = int(input("A que plazo (meses): "))
                datos[num_cedula][fecha_de_pago]["prestamo_quirografario"]["plazo"] = plazo
            else:
                datos[num_cedula][fecha_de_pago]["prestamo_quirografario"] = {}
                datos[num_cedula][fecha_de_pago]["prestamo_quirografario"]["monto"] = 0
                datos[num_cedula][fecha_de_pago]["prestamo_quirografario"]["plazo"] = 0

            abono_prestamo_quirografario = 0

        #anticipo de sueldo
        ultima_clave = list(datos[num_cedula].keys())[-1]
        if ultima_clave != "perfil_de_ingreso" and "anticipo_de_sueldo" in datos[num_cedula][ultima_clave]:
            monto = datos[num_cedula][ultima_clave]["anticipo_de_sueldo"]["monto"]
            plazo = datos[num_cedula][ultima_clave]["anticipo_de_sueldo"]["plazo"]
            if monto != 0 and plazo != 0:
                abono_anticipo_sueldo = monto / plazo
                print(abono_anticipo_sueldo)
                monto = monto - abono_anticipo_sueldo
                datos[num_cedula][fecha_de_pago]["anticipo_de_sueldo"]["monto"] = monto
                plazo = plazo - 1
                datos[num_cedula][fecha_de_pago]["anticipo_de_sueldo"]["plazo"] = plazo
            else:
                abono_anticipo_sueldo = 0

        else:
            anticipo_sueldo = input("Pidio un anticipo (S / N): ").lower()
            if anticipo_sueldo == "s":
                datos[num_cedula][fecha_de_pago]["anticipo_de_sueldo"] = {}
                monto = float(input("Cuánto: $"))
                datos[num_cedula][fecha_de_pago]["anticipo_de_sueldo"]["monto"] = monto
                plazo = int(input("A que plazo (meses): "))
                datos[num_cedula][fecha_de_pago]["anticipo_de_sueldo"]["plazo"] = plazo
            else:
                datos[num_cedula][fecha_de_pago]["anticipo_de_sueldo"] = {}
                datos[num_cedula][fecha_de_pago]["anticipo_de_sueldo"]["monto"] = 0
                datos[num_cedula][fecha_de_pago]["anticipo_de_sueldo"]["plazo"] = 0

            abono_anticipo_sueldo = 0

        #prestamo de empresa
        ultima_clave = list(datos[num_cedula].keys())[-1]
        if ultima_clave != "perfil_de_ingreso" and "prestamo_de_empresa" in datos[num_cedula][ultima_clave]:
            monto = datos[num_cedula][ultima_clave]["prestamo_de_empresa"]["monto"]
            plazo = datos[num_cedula][ultima_clave]["prestamo_de_empresa"]["plazo"]
            if monto != 0 and plazo != 0:
                abono_prestamo_de_empresa = monto / plazo
                print(abono_prestamo_de_empresa)
                monto = monto - abono_prestamo_de_empresa
                datos[num_cedula][fecha_de_pago]["prestamo_de_empresa"]["monto"] = monto
                plazo = plazo - 1
                datos[num_cedula][fecha_de_pago]["prestamo_de_empresa"]["plazo"] = plazo
            else:
                abono_prestamo_de_empresa = 0

        else:
            prestamo_de_empresa = input("Pidio un prestamo a la empresa (S / N): ").lower()
            if prestamo_de_empresa == "s":
                datos[num_cedula][fecha_de_pago]["prestamo_de_empresa"] = {}
                monto = float(input("Cuánto: $"))
                datos[num_cedula][fecha_de_pago]["prestamo_de_empresa"]["monto"] = monto
                plazo = int(input("A que plazo (meses): "))
                datos[num_cedula][fecha_de_pago]["prestamo_de_empresa"]["plazo"] = plazo
            else:
                datos[num_cedula][fecha_de_pago]["prestamo_de_empresa"] = {}
                datos[num_cedula][fecha_de_pago]["prestamo_de_empresa"]["monto"] = 0
                datos[num_cedula][fecha_de_pago]["prestamo_de_empresa"]["plazo"] = 0

            abono_prestamo_de_empresa = 0
        
        #calculo del liquido a pagar
        pago_liquido = salario_t + fondo_reserva - aporte_personal_iess - abono_prestamo_quirografario - abono_anticipo_sueldo - abono_prestamo_de_empresa
        datos[num_cedula][fecha_de_pago]["pago_liquido"] = pago_liquido

        #calculo decimo xiii
        decimo_tercero = salario_t / 12
        datos[num_cedula][fecha_de_pago]["decimo_tercero"] = decimo_tercero

        #calculo decimo xiv
        if dias_inj == 0:
            decimo_cuarto = IESS["salario_basico"] / 12
            datos[num_cedula][fecha_de_pago]["decimo_cuarto"] = decimo_cuarto
        else:
            decimo_cuarto = (IESS["salario_basico"] / 360) * dias_injustificados * 2
            datos[num_cedula][fecha_de_pago]["decimo_cuarto"] = decimo_cuarto

        #calculo de las vacaciones
        if antiguedad >= 5:
            vacaciones = salario_t / (360 / (antiguedad - 4 + 15))
            print(vacaciones)
        elif antiguedad > 19:
            vacaciones = salario_t / (360 / 30)
            print(vacaciones)
        else:
            vacaciones = salario_t / (360 / 15)

        datos[num_cedula][fecha_de_pago]["vacaciones"] = vacaciones

        #calculo del total a pagar
        pago_total = pago_liquido + decimo_tercero + decimo_cuarto + vacaciones
        datos[num_cedula][fecha_de_pago]["total_a_pagar"] = pago_total
        print(pago_total)

        guardar_datos(datos)

    else:
        while num_cedula != "":

            nombre_comp = input("¿Cuál es el nombre del colaborador? ").lower()
            cargo = input("¿Qué cargo ocupa? ").lower()

            #formatea la fecha
            fecha_ingr = input("Por favor digite la fecha de ingreso en formato (d/m/año): ")

            salario = int(input("Salario: $"))

            datos[num_cedula] = {}
            datos[num_cedula]["perfil_de_ingreso"] = {}
            datos[num_cedula]["perfil_de_ingreso"]["nombres_completos"] = nombre_comp
            datos[num_cedula]["perfil_de_ingreso"]["cargo"] = cargo
            datos[num_cedula]["perfil_de_ingreso"]["fecha_ingreso"] = fecha_ingr
            datos[num_cedula]["perfil_de_ingreso"]["salario"] = salario

            guardar_datos(datos)

            num_cedula = input("Porfavor ingrese el número de cédula del colaborador: ")
        
        print()
        print("Gracias")
        print()

if __name__ == "__main__":
    main()
