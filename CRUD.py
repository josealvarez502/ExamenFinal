import _mysql_connector
conexion = _mysql_connector.conexion(
host = "localhost",
user = "root",
password = "123456789",
database = "restaurante_db",
)
cursor  = conexion.cursor()

print("🗃️BIENVENIDOS A RESTAURANTE")
while True:
       print("1.>>📋Agregar plato")
       print("2.>>❌Eliminar plato")
       print("3.>>📄Mostrar el menu")
       print("4.>>👋Salir")
opcion = input("Ingrese la opcion que desee: ")
   if opcion == "1":
       plato = input("Ingrese el plato que desee").strip()



