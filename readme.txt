Proyecto Módulo 3 Python, Talento Digital.

Sistema de registro estudiantil Humanshift (SRE-HS).

----Introducción----

Este sistema facilita el registro de actividades extraprogramáticas a realizarse por parte de Humanshift. Puede registrar los cursos de forma sencilla,
ingresando los nombres y el código del curso a impartir, así como mostrar las vacantes disponibles y la posibilidad de inscribir estudiantes. Cuenta con
una base de datos segura, a través de usuarios y contraseñas, que puede guardar la info requerida.

----Pantalla inicial (main.py)---

Pantalla inicial de la línea de comando del SRE-HS, la cual muestra el siguiente menú (def menu_inicial):
    - 1. Iniciar sesión: si el usuario ya está registrado en el sistema, puede ingresar a este a través de su usuario y contraseña (login.py, def iniciar_sesion).
    - 2. Registrar usuario: si el usuario no se encuentra entre los usuarios registrados, puede obtener sus datos de inicio de sesión en este menú (registro_usuario.py, def registrar_usuario)
    - 3. Salir: cierra el programa si el usuario desea.

Para acceder a cualquiera de estos menúes, se debe teclear el numero correspondiente a la opción deseada.

----Pantalla de registro (registrar_usuario.py)----

Submenú del SRE-HS que permite el registro de usuarios.
    -1. Registrar nuevo usuario: permite a otras personas el obtener acceso al SRE-HS. Solicita su correspondiente usuario y contraseña (def registrar_usuario)
    -2. Volver al menú principal (def menu)

----Pantalla de inicio de sesión (login.py)----

Submenú que permite iniciar sesión a usuarios ya registrados (def iniciar_sesion). Permite tres intentos erróneos antes de cerrar el programa.

----Menú principal (main.py)----

Las siguientes opciones pertenecen al menú principal del SRE-HS, las cuales son accesibles solo si el usuario posee usuario y contraseña (def menu_principal):
    -1. Agregar o eliminar cursos (agregar_cursos.py)
    -2. Inscribir estudiante (inscribir_alumno.py)
    -3. Mostrar cursos disponibles (mostrar_cursos.py)
    -4. Mostrar resumen general (mostrar_resumen.py)
    -5. Salir

--------Opción 1: Agregar o eliminar cursos (agregar_cursos.py)--------
    
    Este menú permite añadir cursos a impartir, o eliminar aquellos que no llegaron al quórum o que no se llevarán a cabo.
        -1. Agregar cursos: permite añadir y registrar cursos nuevos, asignándole un código, un nombre y un cupo (def agregar_curso)
        -2. Eliminar cursos: permite eliminar un curso del sistema, por cualquier razón (def eliminar_curso)
        -3. Volver al menú principal (def menu)

--------Opción 2: Inscribir estudiante (inscribir_alumno.py)-----------

    Este menú permite inscribir un estudiante a un curso determinado o ver las vacantes disponibles-
        -1. Inscribir estudiante: permite ver el catálogo de cursos disponibles, e inscribir al estudiante en la asignatura deseada (def inscribir_estudiante).
        -2. Ver inscripciones: permite ver los estudiantes inscritos por curso, y muestra los cupos disponibles (def ver_inscripciones).
        -3. Volver al me principal (def menu)

--------Opción 3: Mostrar cursos disponibles (mostrar_cursos.py)-------

    Este menú muestra los cursos disponibles, su código y los cupos totales y disponibles (def mostrar_cursos)

--------Opción 4: Mostrar resumen general (mostrar_resumen.py)---------

    Este menú permite ver un resumen general de los docentes y cursos registrados en la plataforma, los cupos totales y disponibles en el momento de la consulta, qué alumno
    está inscrito en qué curso y el total de matrículas realizadas (def mostrar_resumen).

--------Opción 5: Salir del sistema--------

    Permite cerrar sesión y salir del programa.


SRE-HS versión 1.0:
    -16 de julio de 2026
    -Primera versión.

Hecho por Fernando Mancilla Gómez, en Antofagasta, Chile.
