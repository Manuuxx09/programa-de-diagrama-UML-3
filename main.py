from models import Libro, Revista, MaterialDigital, Usuario, Bibliotecario, Sucursal, Prestamo, Penalizacion, Catalogo
from datetime import date, timedelta

def ejecutar_sistema():
    print("==================================================")
    print(" BIBLIOTECA DIGITAL - INICIALIZACIÓN DE SISTEMA ")
    print("==================================================")

    libros = [
        Libro(1, "1984", 1949, "George Orwell", "ISBN001", "Ficción"),
        Libro(2, "Dune", 1965, "Frank Herbert", "ISBN002", "Ciencia Ficción"),
        Libro(3, "El Hobbit", 1937, "J.R.R. Tolkien", "ISBN003", "Fantasía"),
        Libro(4, "Cien Años de Soledad", 1967, "Gabriel García Márquez", "ISBN004", "Realismo Mágico"),
        Libro(5, "Fahrenheit 451", 1953, "Ray Bradbury", "ISBN005", "Ciencia Ficción"),
        Libro(6, "Crónicas Marcianas", 1950, "Ray Bradbury", "ISBN006", "Ciencia Ficción"),
        Libro(7, "Sapiens", 2011, "Yuval Noah Harari", "ISBN007", "Historia"),
        Libro(8, "El Alquimista", 1988, "Paulo Coelho", "ISBN008", "Aventura"),
        Libro(9, "Drácula", 1897, "Bram Stoker", "ISBN009", "Terror"),
        Libro(10, "Frankenstein", 1818, "Mary Shelley", "ISBN010", "Ciencia Ficción")
    ]

    revistas = [
        Revista(11, "National Geographic", 2023, 150, "Mensual"),
        Revista(12, "Time", 2023, 502, "Semanal"),
        Revista(13, "Nature", 2023, 800, "Semanal"),
        Revista(14, "Science", 2022, 650, "Mensual"),
        Revista(15, "Forbes", 2023, 300, "Mensual"),
        Revista(16, "Wired", 2023, 120, "Mensual"),
        Revista(17, "The Economist", 2023, 900, "Semanal"),
        Revista(18, "Vogue", 2023, 400, "Mensual"),
        Revista(19, "Rolling Stone", 2022, 105, "Mensual"),
        Revista(20, "Muy Interesante", 2023, 340, "Mensual")
    ]

    digitales = [
        MaterialDigital(21, "Aprende Python", 2022, "PDF", "url/python.pdf", 5.5),
        MaterialDigital(22, "IA para Todos", 2023, "EPUB", "url/ia.epub", 12.0),
        MaterialDigital(23, "Guía de Linux", 2021, "PDF", "url/linux.pdf", 8.2),
        MaterialDigital(24, "Curso de Redes", 2020, "MP4", "url/redes.mp4", 500.0),
        MaterialDigital(25, "Historia del Arte", 2019, "PDF", "url/arte.pdf", 45.0),
        MaterialDigital(26, "Manual de C++", 2022, "EPUB", "url/cpp.epub", 3.4),
        MaterialDigital(27, "Cálculo Avanzado", 2021, "PDF", "url/calculo.pdf", 15.6),
        MaterialDigital(28, "Diseño Web", 2023, "HTML", "url/web.zip", 25.0),
        MaterialDigital(29, "Podcast: Tecnología", 2023, "MP3", "url/tech.mp3", 55.0),
        MaterialDigital(30, "Fotografía Básica", 2020, "PDF", "url/foto.pdf", 110.0)
    ]

    usuarios = [
        Usuario(101, "Ana Silva"),
        Usuario(102, "Luis Pérez"),
        Usuario(103, "Carlos Gómez"),
        Usuario(104, "María López"),
        Usuario(105, "Jorge Díaz"),
        Usuario(106, "Lucía Fernández"),
        Usuario(107, "Pedro Ramírez"),
        Usuario(108, "Sofía Torres"),
        Usuario(109, "Miguel Ruiz"),
        Usuario(110, "Elena Castro")
    ]

    sucursal_centro = Sucursal(1, "Sucursal Centro")
    sucursal_norte = Sucursal(2, "Sucursal Norte")
    biblio = Bibliotecario(99, "Admin Roberto")
    catalogo_global = Catalogo()

    for lib in libros[:5]: sucursal_centro.agregar_material(lib)
    for lib in libros[5:]: sucursal_norte.agregar_material(lib)
    for rev in revistas: sucursal_centro.agregar_material(rev)
    for dig in digitales: sucursal_norte.agregar_material(dig)

    print("\n--- REGISTRO MANUAL DE INVENTARIO ---")
    print("\n>>> LIBROS:")
    for lib in libros: print(lib)
    
    print("\n>>> REVISTAS:")
    for rev in revistas: print(rev)
    
    print("\n>>> MATERIALES DIGITALES:")
    for dig in digitales: print(dig)

    print("\n--- REGISTRO MANUAL DE USUARIOS ---")
    for usr in usuarios: print(usr)

    print("\n" + "="*50)
    print(" PRUEBA DE RETOS (LÓGICA DEL SISTEMA) ")
    print("==================================================")

    usr_prueba = usuarios[0]
    lib_prueba = libros[0]

    p1 = Prestamo(1, date.today(), date.today() + timedelta(days=7), usr_prueba, lib_prueba)
    print(biblio.gestionar_prestamo(p1))

    print("\n")
    usr_dos = usuarios[1]
    p2 = Prestamo(2, date.today(), date.today() + timedelta(days=7), usr_dos, lib_prueba)
    print(biblio.gestionar_prestamo(p2))

    print("\n>>> INICIANDO BÚSQUEDA EN CATÁLOGO...")
    resultados_autor = catalogo_global.buscar_por_autor(libros, "Ray Bradbury")
    for r in resultados_autor: 
        print(f" -> {r.titulo}")

    print("\n[SISTEMA]: Buscando ubicación de 'Frankenstein'...")
    resultados_suc = catalogo_global.buscar_en_todas_sucursales([sucursal_centro, sucursal_norte], "Frankenstein")
    for suc, mat in resultados_suc: 
        print(f" -> {mat.titulo} en {suc}")

    print("\n>>> INICIANDO TRANSFERENCIA...")
    print(biblio.transferir_material(libros[1], sucursal_centro, sucursal_norte))

    print("\n>>> MULTA...")
    penalizacion = Penalizacion()
    penalizacion.calcular_multa(4)
    print(penalizacion.bloquear_usuario(usr_prueba))

    print("\n")
    p3 = Prestamo(3, date.today(), date.today() + timedelta(days=7), usr_prueba, libros[2])
    print(biblio.gestionar_prestamo(p3))

    print("\n--- FIN ---")

def main():
    while True:
        print("\nMENU")
        print("1. Ejecutar sistema")
        print("2. Salir")
        op = input("Opcion: ")

        if op == "1":
            ejecutar_sistema()
        elif op == "2":
            break
        else:
            print("opcion invalida")

if __name__ == "__main__":
    main()