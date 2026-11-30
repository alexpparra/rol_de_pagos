import json
from datetime import datetime

def leer_datos():
    with open("datos.json", "r") as archivo:
        datos = json.load(archivo)
    return datos


def guardar_datos(datos):
    with open("datos.json", "w") as archivo:
        json.dump(datos, archivo, indent=4)

def main():
    print("Andes S.A.")
    print("Rol de Pagos")

    datos = leer_datos()

    print("Datos actuales:", datos)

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
            dias_inj = int(dias_inj)
            dias_ing = datos[num_cedula][fecha_de_pago]["dias_injustificados"] = dias_inj * salario_dias * 2
        else:
            dias_ing = datos[num_cedula][fecha_de_pago]["dias_injustificados"] = 0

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
        aporte_personal_iess = (salario_t + horas_extra + horas_suple + horas_noct + comisiones) * 0.0945
        aporte_personal_iess = datos[num_cedula][fecha_de_pago]["aporte_personal_iess"] = aporte_personal_iess

        #calculo del aporte patronal del IESS
        aporte_patronal_iess = (salario_t + horas_extra + horas_suple + horas_noct + comisiones) * 0.1115
        aporte_patronal_iess = datos[num_cedula][fecha_de_pago]["aporte_patronal_iess"] = aporte_patronal_iess

        #prestamo quirografario
        if "prestamo_quirografario" in datos[num_cedula][fecha_de_pago]:
            monto = datos[num_cedula][fecha_de_pago]["prestamo_quirografario"]["monto"]
            plazo = datos[num_cedula][fecha_de_pago]["prestamo_quirografario"]["plazo"]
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

            abono_prestamo_quirografario = 0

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
