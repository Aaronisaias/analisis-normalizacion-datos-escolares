import pandas as pd
import pyodbc as py

#Funciones Automatizadas
def carguar_archivo(opcion, arch):
    if opcion == "csv":
        df = pd.read_csv(f"{arch}.csv")
    else:
        df = pd.read_excel(f"{arch}.xlsx")    
    return df
    
def conexion_sql(dtabase, nomb_tabla):
    try:
        conexion = py.connect("SERVER=localhost;"
                              "DRIVER={ODBC Driver 17 for SQL Server};"
                              f"DATABASE={dtabase};"
                              "Trusted_Connection=yes;")
    except Exception as error:
        print(f"¡Error al Carguar los Datos!:{error}")
    tb = pd.read_sql(f"SELECT * FROM dbo.{nomb_tabla}", con=conexion)
    cursor = conexion.cursor()
    return tb, cursor, conexion
    
def resumen_tabla(tabla):
    print("-"*20)
    print("-"*20)
    print("Resumen de la Tabla")
    print("-"*20)
    print("-"*20)
    print(tabla.head())
    print("-"*20)
    print("-"*20)
    print("Descripcion")
    print(tabla.describe())
    print("-"*20)
    print("-"*20)
    print("Columnas")
    print(tabla.columns)
    print("-"*20)
    print("-"*20)
    print("Cantidad de nulls")
    print(tabla.isnull().sum())
    print("-"*20)
    
#Variables Constantes
tb = carguar_archivo("csv", "datos_desnormalizados_5000")
resumen = resumen_tabla(tb)
tabla, cursor, conexion = conexion_sql("mibasededatos", "pago_tabla")

#Analisis
tb = tb.drop_duplicates("ID_Registro")
tb = tb.drop_duplicates("Email_Estudiante")
tb["Nombre"] = tb["Nombre_Estudiante"].str.split(' ', expand=True).iloc[:, 0]
tb["Apellido"] = tb["Nombre_Estudiante"].str.split(' ', expand=True).iloc[:, 1]
tb = tb.drop("Nombre_Estudiante", axis=1)
tb = tb.rename(columns={
    "Curso_Asignado": "Curso"
})
print(tb)


#for _, fila in tabla.iterrows():
#   cursor.execute("""INSERT INTO dbo.aula_tabla(Nombre, Apellido, Email_estudiante) VALUES(?, ?, ?)""",
#                  (
#                     fila["Nombre"],
#                     fila["Apellido"],
#                     fila["Email_Estudiante"]
#                     ))
#conexion.commit()
#print("¡Datos carguados Exitosamentes!")

#for _, fila in tabla.iterrows():
#   cursor.execute("""INSERT INTO dbo.profesores_tabla(Nombre, Email_profesor) VALUES(?, ?)""",
#                  (
#                     fila["Profesor_Curso"],
#                     fila["Email_Profesor"]
#                     ))
#conexion.commit()
#print("¡Datos carguados Exitosamentes!")

#for _, fila in tabla.iterrows():
#   cursor.execute("""INSERT INTO dbo.curso_tabla(Curso) VALUES(?)""",
#                  (
#                     fila["Curso"]
#                     ))
#conexion.commit()
#print("¡Datos carguados Exitosamentes!")

#for _, fila in tabla.iterrows():
#   cursor.execute("""INSERT INTO dbo.departamento_tabla(Departamento) VALUES(?)""",
#                  (
#                     fila["Departamento"]
#                     ))
#conexion.commit()
#print("¡Datos carguados Exitosamentes!")

#for _, fila in tabla.iterrows():
#   cursor.execute("""INSERT INTO dbo.aula_tabla(Aula) VALUES(?)""",
#                  (
#                     fila["Aula"]
#                     ))
#conexion.commit()
#print("¡Datos carguados Exitosamentes!")

#for _, fila in tabla.iterrows():
#   cursor.execute("""INSERT INTO dbo.pago_tabla(Estado, Metodo) VALUES(?, ?)""",
#                  (
#                     fila["Estado_Pago"],
#                     fila["Metodo_Pago"]
#                     ))
#conexion.commit()
#print("¡Datos carguados Exitosamentes!")