import pandas as pd
archivo =r"C:\Users\berar\red\Desktop\phyton 3\unidad 3 taller 9 datos_relacionales.xlsx"

df=pd.read_excel(archivo, sheet_name='Hoja1')


print(df)

import pymysql

# Conexión con MySQL Workbench
conexion = pymysql.connect(
    host='localhost',
    user='root',
    password='',  # Si tienes contraseña en MySQL, escríbela aquí
    database='taller_unidad3'
)

cursor = conexion.cursor()
print("✅ Conexión exitosa a la base de datos")

# Crear tabla si no existe
cursor.execute('''
CREATE TABLE IF NOT EXISTS empleados (
    Employee_ID VARCHAR(20),
    Full_Name VARCHAR(100),
    Job_Title VARCHAR(100),
    Department VARCHAR(100),
    Business_Unit VARCHAR(100),
    Gender VARCHAR(20),
    Ethnicity VARCHAR(50),
    Age INT,
    Annual_Salary FLOAT,
    Bonus FLOAT
)
''')
conexion.commit()
print("✅ Tabla 'empleados' creada correctamente")

conexion.close()

import pymysql

# --- CONEXIÓN A MYSQL ---
conexion = pymysql.connect(
    host='localhost',
    user='root',
    password='',  # escribe tu contraseña si tienes una
    database='taller_unidad3'
)

cursor = conexion.cursor()

# --- INSERTAR DATOS DEL EXCEL ---
for i, fila in df.iterrows():
    sql = '''
    INSERT INTO empleados (Employee_ID, Full_Name, Job_Title, Department, Business_Unit, Gender, Ethnicity, Age, Annual_Salary, Bonus)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    '''
    valores = (
        fila['Employee_ID'],
        fila['Full_Name'],
        fila['Job_Title'],
        fila['Department'],
        fila['Business_Unit'],
        fila['Gender'],
        fila['Ethnicity'],
        int(fila['Age']),
        float(fila['Annual_Salary']),
        float(fila['Bonus'])
    )
    cursor.execute(sql, valores)

conexion.commit()
print("✅ Datos insertados correctamente en la tabla empleados.")

conexion.close()




