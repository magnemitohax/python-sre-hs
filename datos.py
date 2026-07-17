"""
Módulo de datos compartidos del sistema HumanShift.
Todos los demás módulos importan este archivo para leer y modificar
la misma información (usuarios, cursos, inscripciones y alumnos).
"""

usuarios = {}        # diccionario {usuario: contraseña}
cursos = {}           # diccionario {codigo: (nombre, cupos_totales, cupos_disponibles)}
inscripciones = []    # lista de tuplas (alumno, curso)
alumnos = set()       # conjunto de nombres de alumnos inscritos (sin duplicados)
