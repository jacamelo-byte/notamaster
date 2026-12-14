import os

ARCHIVO_DATOS = "notamaster_datos.txt"
UMBRAL_RIESGO_PAPA = 3.0


def limpiar_texto(texto):
    """Limpia caracteres separadores para evitar errores al guardar en archivo de texto."""
    return texto.replace("|", "/").strip()


def leer_entero_positivo(mensaje):
    """Solicita un entero positivo con validación de entrada."""
    while True:
        valor_str = input(mensaje).strip()
        if valor_str.isdigit():
            valor = int(valor_str)
            if valor > 0:
                return valor
        print("Entrada inválida. Ingresa un número entero mayor que 0.")


def leer_flotante_en_rango(mensaje, minimo, maximo):
    """Solicita un número decimal dentro de un rango válido [minimo, maximo]."""
    while True:
        valor_str = input(mensaje).replace(",", ".").strip()
        try:
            valor = float(valor_str)
            if minimo <= valor <= maximo:
                return valor
        except ValueError:
            pass
        print(f"Entrada inválida. Ingresa un número entre {minimo} y {maximo}.")


def sumar_ponderado_recursivo(materias, indice=0):
    """
    Función recursiva que calcula la suma de (nota * créditos)
    y el total de créditos de una lista de materias.
    Retorna una tupla: (suma_ponderada, total_creditos)
    """
    # Caso base: se recorrieron todas las materias de la lista
    if indice >= len(materias):
        return 0.0, 0

    materia = materias[indice]
    aporte_actual = materia["nota"] * materia["creditos"]
    creditos_actuales = materia["creditos"]

    # Llamada recursiva hacia la siguiente materia
    aporte_resto, creditos_resto = sumar_ponderado_recursivo(materias, indice + 1)

    return aporte_actual + aporte_resto, creditos_actuales + creditos_resto


def calcular_papa(materias):
    """Calcula el P.A.P.A. ponderado por créditos y devuelve (papa, total_creditos)."""
    if not materias:
        return 0.0, 0
    suma_ponderada, total_creditos = sumar_ponderado_recursivo(materias)
    if total_creditos == 0:
        return 0.0, 0
    return suma_ponderada / total_creditos, total_creditos


def guardar_datos(estudiantes, ruta_archivo=ARCHIVO_DATOS):
    """Guarda estudiantes, credenciales y materias con créditos en un archivo de texto."""
    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
        for est in estudiantes:
            codigo = limpiar_texto(est["codigo"])
            nombre = limpiar_texto(est["nombre"])
            pin = limpiar_texto(est["pin"])
            materias_serializadas = []
            for mat in est["materias"]:
                nombre_mat = limpiar_texto(mat["nombre"])
                materias_serializadas.append(f"{nombre_mat}~{mat['creditos']}~{mat['nota']}")
            bloque_materias = ";".join(materias_serializadas)
            archivo.write(f"{codigo}|{nombre}|{pin}|{bloque_materias}\n")


def cargar_datos(ruta_archivo=ARCHIVO_DATOS):
    """Carga los datos desde el archivo de texto si existe."""
    estudiantes = []
    if not os.path.exists(ruta_archivo):
        return estudiantes

    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if not linea:
                continue
            partes = linea.split("|")
            if len(partes) < 3:
                continue

            codigo = partes[0]
            nombre = partes[1]
            pin = partes[2]
            bloque_materias = partes[3] if len(partes) > 3 else ""

            materias = []
            if bloque_materias:
                for item in bloque_materias.split(";"):
                    campos = item.split("~")
                    if len(campos) == 3:
                        try:
                            materias.append({
                                "nombre": campos[0],
                                "creditos": int(campos[1]),
                                "nota": float(campos[2])
                            })
                        except ValueError:
                            continue

            estudiantes.append({
                "codigo": codigo,
                "nombre": nombre,
                "pin": pin,
                "materias": materias
            })

    return estudiantes


def buscar_estudiante(estudiantes, codigo):
    """Busca un estudiante por código y retorna su diccionario o None."""
    codigo_norm = codigo.strip().lower()
    for est in estudiantes:
        if est["codigo"].lower() == codigo_norm:
            return est
    return None


def registrar_estudiante(estudiantes):
    """Registra un nuevo estudiante y guarda los cambios."""
    print("\n--- REGISTRO DE ESTUDIANTE ---")
    while True:
        codigo = limpiar_texto(input("Código estudiantil: "))
        if not codigo:
            print("El código no puede estar vacío.")
            continue
        if buscar_estudiante(estudiantes, codigo) is not None:
            print("Ya existe un estudiante registrado con ese código.")
            continue
        break

    while True:
        nombre = limpiar_texto(input("Nombre completo: "))
        if nombre:
            break
        print("El nombre no puede estar vacío.")

    while True:
        pin = input("Crea una contraseña o PIN numérico (mínimo 4 caracteres): ").strip()
        if len(pin) >= 4:
            break
        print("La contraseña/PIN debe tener al menos 4 caracteres.")

    nuevo_estudiante = {
        "codigo": codigo,
        "nombre": nombre,
        "pin": pin,
        "materias": []
    }
    estudiantes.append(nuevo_estudiante)
    guardar_datos(estudiantes)
    print(f"Estudiante '{nombre}' registrado exitosamente.")


def iniciar_sesion(estudiantes):
    """Valida código y contraseña/PIN para iniciar sesión."""
    print("\n--- INICIO DE SESIÓN ---")
    codigo = input("Código estudiantil: ").strip()
    pin = input("Contraseña o PIN: ").strip()

    estudiante = buscar_estudiante(estudiantes, codigo)
    if estudiante and estudiante["pin"] == pin:
        print(f"Bienvenido/a, {estudiante['nombre']}.")
        return estudiante

    print("Credenciales incorrectas.")
    return None


def agregar_materia(estudiante, estudiantes):
    """Agrega una asignatura con sus créditos y nota al estudiante activo."""
    print("\n--- REGISTRAR MATERIA Y NOTA ---")
    while True:
        nombre_materia = limpiar_texto(input("Nombre de la asignatura: "))
        if nombre_materia:
            break
        print("El nombre de la asignatura no puede estar vacío.")

    creditos = leer_entero_positivo("Número de créditos: ")
    nota = leer_flotante_en_rango("Calificación (0.0 a 5.0): ", 0.0, 5.0)

    estudiante["materias"].append({
        "nombre": nombre_materia,
        "creditos": creditos,
        "nota": round(nota, 2)
    })
    guardar_datos(estudiantes)
    print(f"Materia '{nombre_materia}' guardada.")


def ver_reporte_papa(estudiante):
    """Muestra las materias en formato tabla/matriz, el P.A.P.A. y la alerta de riesgo."""
    print("\n--- REPORTE ACADÉMICO Y P.A.P.A. ---")
    print(f"Estudiante: {estudiante['nombre']} ({estudiante['codigo']})")

    materias = estudiante["materias"]
    if not materias:
        print("Aún no tienes materias registradas.")
        return

    # Matriz de visualización: cada fila representa [Asignatura, Créditos, Nota, Aporte]
    matriz_reporte = []
    for mat in materias:
        aporte = round(mat["nota"] * mat["creditos"], 2)
        matriz_reporte.append([mat["nombre"], mat["creditos"], f"{mat['nota']:.2f}", f"{aporte:.2f}"])

    print(f"{'Asignatura':<28} {'Créditos':<10} {'Nota':<8} {'Nota*Créd':<10}")
    print("-" * 60)
    for fila in matriz_reporte:
        print(f"{fila[0]:<28} {fila[1]:<10} {fila[2]:<8} {fila[3]:<10}")

    papa, total_creditos = calcular_papa(materias)
    print("-" * 60)
    print(f"Total de créditos cursados: {total_creditos}")
    print(f"P.A.P.A. calculado: {papa:.2f} / 5.00")

    if papa < UMBRAL_RIESGO_PAPA:
        print(f"ALERTA DE RIESGO ACADÉMICO: Tu P.A.P.A. está por debajo de {UMBRAL_RIESGO_PAPA:.2f}.")
    else:
        print("Estado académico: Normal (sin alerta de riesgo).")


def menu_estudiante(estudiante, estudiantes):
    """Menú interno una vez que el estudiante inicia sesión."""
    while True:
        print(f"\n=== NOTAMASTER | Sesión: {estudiante['nombre']} ===")
        print("1. Registrar materia, créditos y nota")
        print("2. Consultar materias, P.A.P.A. y estado de riesgo")
        print("3. Cerrar sesión")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            agregar_materia(estudiante, estudiantes)
        elif opcion == "2":
            ver_reporte_papa(estudiante)
        elif opcion == "3":
            guardar_datos(estudiantes)
            print("Sesión cerrada.")
            break
        else:
            print("Opción no válida.")


def menu_principal():
    """Menú principal del sistema en consola."""
    estudiantes = cargar_datos()

    while True:
        print("\n===============================")
        print(" SISTEMA NOTAMASTER ")
        print("===============================")
        print("1. Registrarse como estudiante")
        print("2. Iniciar sesión")
        print("3. Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            registrar_estudiante(estudiantes)
        elif opcion == "2":
            sesion = iniciar_sesion(estudiantes)
            if sesion is not None:
                menu_estudiante(sesion, estudiantes)
        elif opcion == "3":
            guardar_datos(estudiantes)
            print("Datos guardados. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    menu_principal()
