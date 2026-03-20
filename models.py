from datetime import date, timedelta

# ==========================================
# 1. MÓDULO DE MATERIALES
# ==========================================
class Material:
    def __init__(self, id_material, titulo, anio_publicacion, disponible=True):
        self.id_material = id_material
        self.titulo = titulo
        self.anio_publicacion = anio_publicacion
        self.disponible = disponible

    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f"ID: {self.id_material} | {self.titulo} ({self.anio_publicacion}) - {estado}"

class Libro(Material):
    def __init__(self, id_material, titulo, anio_publicacion, autor, isbn, genero, disponible=True):
        super().__init__(id_material, titulo, anio_publicacion, disponible)
        self.autor = autor
        self.isbn = isbn
        self.genero = genero

class Revista(Material):
    def __init__(self, id_material, titulo, anio_publicacion, edicion, periodicidad, disponible=True):
        super().__init__(id_material, titulo, anio_publicacion, disponible)
        self.edicion = edicion
        self.periodicidad = periodicidad

class MaterialDigital(Material):
    def __init__(self, id_material, titulo, anio_publicacion, tipo_archivo, url_descarga, tamano_mb, disponible=True):
        super().__init__(id_material, titulo, anio_publicacion, disponible)
        self.tipo_archivo = tipo_archivo
        self.url_descarga = url_descarga
        self.tamano_mb = tamano_mb

# ==========================================
# 2. MÓDULO DE USUARIOS Y SEDES
# ==========================================
class Persona:
    def __init__(self, id_persona, nombre):
        self.id_persona = id_persona
        self.nombre = nombre

class Usuario(Persona):
    def __init__(self, id_persona, nombre, limite_prestamos=3):
        super().__init__(id_persona, nombre)
        self.limite_prestamos = limite_prestamos
        self.lista_activa = []
        self.bloqueado = False
    
    def __str__(self):
        estado = "BLOQUEADO" if self.bloqueado else "ACTIVO"
        return f"Usuario: {self.nombre} | ID: {self.id_persona} - {estado} (Préstamos: {len(self.lista_activa)}/{self.limite_prestamos})"

class Sucursal:
    def __init__(self, id_sucursal, nombre):
        self.id_sucursal = id_sucursal
        self.nombre = nombre
        self.catalogo_local = []
    
    def agregar_material(self, material):
        self.catalogo_local.append(material)

class Bibliotecario(Persona):
    def gestionar_prestamo(self, prestamo):
        return prestamo.procesar()

    def transferir_material(self, material, sucursal_origen, sucursal_destino):
        if material in sucursal_origen.catalogo_local:
            sucursal_origen.catalogo_local.remove(material)
            sucursal_destino.catalogo_local.append(material)
            return f"[SISTEMA]: Material '{material.titulo}' transferido de {sucursal_origen.nombre} a {sucursal_destino.nombre}."
        return "[ERROR]: Material no encontrado en la sucursal de origen."

# ==========================================
# 3. GESTIÓN DE PRÉSTAMOS Y PENALIZACIONES
# ==========================================
class Prestamo:
    def __init__(self, id_prestamo, fecha_inicio, fecha_devolucion, usuario, material):
        self.id_prestamo = id_prestamo
        self.fecha_inicio = fecha_inicio
        self.fecha_devolucion = fecha_devolucion
        self.usuario = usuario
        self.material = material

    def procesar(self):
        print(f">>> INICIANDO PROCESO DE PRÉSTAMO...")
        print(f"Usuario: {self.usuario.nombre} | Material: {self.material.titulo}")
        print("[SISTEMA]: Verificando disponibilidad y estado del usuario...")
        
        if self.usuario.bloqueado:
            return "[ERROR]: El usuario está bloqueado por multas pendientes."
        if not self.material.disponible:
            return f"[ERROR]: El material '{self.material.titulo}' ya está ocupado."
        if len(self.usuario.lista_activa) >= self.usuario.limite_prestamos:
            return "[ERROR]: El usuario ha alcanzado el límite de préstamos activos."
        
        self.material.disponible = False
        self.usuario.lista_activa.append(self)
        return "[OK]: Préstamo registrado y material bloqueado con éxito."

class Penalizacion:
    def __init__(self, monto=0.0, motivo="Retraso general", pagada=False):
        self.monto = monto
        self.motivo = motivo
        self.pagada = pagada

    def calcular_multa(self, dias_retraso):
        self.monto = dias_retraso * 15.0 # Ejemplo: 15 pesos por día de retraso
        self.motivo = f"Retraso de {dias_retraso} días en devolución"
        return self.monto

    def bloquear_usuario(self, usuario):
        usuario.bloqueado = True
        return f"[SISTEMA]: Usuario {usuario.nombre} ha sido BLOQUEADO. Motivo: {self.motivo}. Multa a pagar: ${self.monto}"

class Catalogo:
    def buscar_por_autor(self, lista_materiales, autor):
        resultados = [m for m in lista_materiales if hasattr(m, 'autor') and m.autor.lower() == autor.lower()]
        return resultados

    def buscar_en_todas_sucursales(self, sucursales, titulo):
        resultados = []
        for sucursal in sucursales:
            for material in sucursal.catalogo_local:
                if material.titulo.lower() == titulo.lower():
                    resultados.append((sucursal.nombre, material))
        return resultados