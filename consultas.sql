CREATE TABLE estudiantes_tabla (
ID_estudiante INT PRIMARY KEY IDENTITY (1,1),
Nombre VARCHAR(100),
Apellido VARCHAR(100),
Email_estudiante VARCHAR(120)
)

CREATE TABLE profesores_tabla (
ID_profesor INT PRIMARY KEY IDENTITY (1,1),
Nombre VARCHAR(100),
Email_profesor VARCHAR(120)
)

CREATE TABLE curso_tabla (
ID_curso INT PRIMARY KEY IDENTITY (1,1),
Curso VARCHAR(100),
)

CREATE TABLE departamento_tabla (
ID_departamento INT PRIMARY KEY IDENTITY (1,1),
Departamento VARCHAR(200)
)

CREATE TABLE aula_tabla (
ID_aula INT PRIMARY KEY IDENTITY (1,1),
Aula VARCHAR(100)
)

CREATE TABLE pago_tabla (
ID_pago INT PRIMARY KEY IDENTITY (1,1),
Estado VARCHAR(120),
Metodo VARCHAR(120)
)

