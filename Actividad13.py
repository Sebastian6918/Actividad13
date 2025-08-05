estudiantes = {}

def agregar_estudiante():
    try:
        carnet = input("ID del estudiante: ")
        if carnet in estudiantes:
            print("Ese ID ya está registrado.")
            return
        nombre = input("Nombre completo: ")
        carrera = input("Carrera o programa académico: ")
        if not nombre or not carrera:
            print("Nombre y carrera no pueden estar vacíos.")
            return
        estudiantes[carnet] = {
            "nombre": nombre,
            "carrera": carrera,
            "cursos": {}
        }
        print("Estudiante registrado.")
    except:
        print("Ocurrió un error al agregar el estudiante.")

def agregar_curso():
    carnet = input("ID del estudiante: ")
    if carnet not in estudiantes:
        print("Estudiante no encontrado.")
        return
    curso = input("Nombre del curso: ")
    if not curso:
        print("El curso no puede estar vacío.")
        return
    try:
        nota = float(input("Nota final (0-100): "))
        if nota < 0 or nota > 100:
            print("La nota debe estar entre 0 y 100.")
            return
        estudiantes[carnet]["cursos"][curso] = nota
        print("Curso agregado correctamente.")
    except:
        print("La nota debe ser un número válido.")

def consultar_estudiante():
    carnet = input("ID del estudiante: ")
    if carnet not in estudiantes:
        print("Estudiante no encontrado.")
        return
    print("Nombre:", estudiantes[carnet]["nombre"])
    print("Carrera:", estudiantes[carnet]["carrera"])
    if estudiantes[carnet]["cursos"]:
        for curso, nota in estudiantes[carnet]["cursos"].items():
            print("Curso:", curso, "- Nota:", nota)
    else:
        print("No tiene cursos registrados.")

def calcular_promedio():
    carnet = input("ID del estudiante: ")
    if carnet not in estudiantes:
        print("Estudiante no encontrado.")
        return
    cursos = estudiantes[carnet]["cursos"]
    if not cursos:
        print("No tiene cursos registrados.")
        return
    total = sum(cursos.values())
    promedio = total / len(cursos)
    print("Promedio general:", round(promedio, 2))

def verificar_aprobacion():
    carnet = input("ID del estudiante: ")
    if carnet not in estudiantes:
        print("Estudiante no encontrado.")
        return
    cursos = estudiantes[carnet]["cursos"]
    if not cursos:
        print("No hay cursos registrados.")
        return
    for curso, nota in cursos.items():
        if nota >= 61:
            print(f"{curso}: Aprobado")
        else:
            print(f"{curso}: Reprobado")

def mostrar_todos():
    if not estudiantes:
        print("No hay estudiantes registrados.")
        return
    for carnet in estudiantes:
        print("\nID:", carnet)
        print("Nombre:", estudiantes[carnet]["nombre"])
        print("Carrera:", estudiantes[carnet]["carrera"])
        if estudiantes[carnet]["cursos"]:
            for curso, nota in estudiantes[carnet]["cursos"].items():
                print("Curso:", curso, "- Nota:", nota)
        else:
            print("Sin cursos registrados.")

def menu():
    while True:
        print("\n--- MENÚ ---")
        print("1. Agregar estudiante")
        print("2. Agregar curso con nota")
        print("3. Consultar estudiante")
        print("4. Calcular promedio")
        print("5. Verificar aprobación")
        print("6. Mostrar todos los estudiantes")
        print("7. Salir")
        opcion = input("Opción: ")
        match opcion:
            case "1":
                agregar_estudiante()
            case "2":
                agregar_curso()
            case "3":
                consultar_estudiante()
            case "4":
                calcular_promedio()
            case "5":
                verificar_aprobacion()
            case "6":
                mostrar_todos()
            case "7":
                print("Programa finalizado.")
                break
            case _:
                print("Opción inválida.")

menu()
