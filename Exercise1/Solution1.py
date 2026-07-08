import os, pathlib, shutil
from io import open

ruta_abs = str(pathlib.Path().absolute()) + "/Exercise1"
os.mkdir(ruta_abs + "/practica_archivos")

ruta_file = ruta_abs + "/practica_archivos/notas.txt"
file = open(ruta_file, "a+")
file.write("Python\n")
file.write("Archivos\n")
file.write("Directorios\n")
file.close()

file = open(ruta_file, "r")
contenido = file.readlines()
for line in contenido:
    print(f"{contenido.index(line)}.- {line}")
file.close()

shutil.copyfile(ruta_file, ruta_abs + "/practica_archivos/notas_copia.txt")
os.mkdir(ruta_abs + "/respaldo")
shutil.move(ruta_abs + "/practica_archivos/notas_copia.txt", ruta_abs + "/respaldo")

os.remove(ruta_file)

remaining_files = os.listdir(ruta_abs + "/practica_archivos")
for file in remaining_files:
    print(f"{remaining_files.index(file)}.- {file}")



