# NoteApp - Aplicación de Notas Simple
VERSION = "1.0.0"

# HU 1: Implementación de la lista de notas
notas = []

def cargar_notas():
    """Simula la carga de notas desde un archivo."""
    # print("-> Base: Notas cargadas inicialmente.") # Línea comentada/eliminada
    # HU 2: (Se implementará después)
    print("\n¡Bienvenido a NoteApp!")

# HU 1: Función para ver las notas
def ver_notas():
    print("\n--- TUS NOTAS ---")
    if not notas:
        print("Aún no tienes notas. ¡Es hora de agregar una!")
    else:
        for i, nota in enumerate(notas):
            print(f"{i+1}. {nota}")
    print("-------------------")


def mostrar_menu():
    print(f"\n--- NoteApp v{VERSION} ---") # Se incluye VERSION (HU 5)
    print("1. Ver notas") # Opción 1 conectada a la HU 1
    print("2. Agregar nota")
    print("3. Salir")

if __name__ == "__main__":
    cargar_notas()

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ")
        
        if opcion == '1':
            ver_notas() # Llamada a la nueva función de la HU 1
        elif opcion == '2':
            agregar_nota() # <-- Llama a la nueva función de la HU 3
        elif opcion == '3':
            print("¡Gracias por usar NoteApp! 👋")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")

            # HU 3: Función para agregar una nueva nota
def agregar_nota():
    print("\n--- AGREGAR NOTA ---")
    texto = input("Escribe tu nueva nota: ")
    if texto:
        # En una HU posterior se añadiría la fecha (HU 4)
        notas.append(texto)
        print("✅ Nota agregada exitosamente.")
    else:
        print("❌ La nota no puede estar vacía.")
    print("----------------------")