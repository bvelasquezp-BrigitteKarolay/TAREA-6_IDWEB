# TAREA 6
# AUTORA: BRIGITTE KAROLAY VELASQUEZ PUMA

import math
import json
import time
import random
import asyncio
import unicodedata
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
from typing import List

# EJERCICIO 1 
class Persona:
    def __init__(self, nombre: str, edad: int, dni: str):
        self.nombre = nombre
        self.edad = edad
        self.dni = dni

    def presentarse(self):
        print(f"Hola, mi nombre es {self.nombre}, tengo {self.edad} años y mi DNI es {self.dni}.")



# EJERCICIO 2 
class Empleado:
    def __init__(self, nombre: str, sueldo: float):
        self.nombre = nombre
        self.sueldo = sueldo

    def mostrar_info(self):
        print(f"Empleado - Nombre: {self.nombre} | Sueldo: {self.sueldo:.2f}")


class Gerente(Empleado):
    def __init__(self, nombre: str, sueldo: float, departamento: str):
        super().__init__(nombre, sueldo)
        self.departamento = departamento

    def mostrar_info(self):
        print(f"Gerente  - Nombre: {self.nombre} | Sueldo: {self.sueldo:.2f} | Departamento: {self.departamento}")



# EJERCICIO 3 
class Libro:
    def __init__(self, titulo: str, autor: str, paginas: int):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    @staticmethod
    def es_extenso(libro) -> bool:
        
        return libro.paginas > 300



# EJERCICIO 4 
def pedir_entero_interactivo(prompt: str) -> int:
    while True:
        s = input(prompt).strip()
        try:
            v = int(s)
            return v
        except ValueError:
            print("ENTRADA INVALIDA. INGRESE UN ENTERO VALIDO.")



# EJERCICIO 5
def ejercicio_5():
    lista = ["rojo", "verde", "azul", "negro", "blanco"]  
    print("LISTA:", lista)

    try:
        indice = int(input("Ingrese un índice (0 a 4): ").strip())
        elemento = lista[indice]  
        print("Elemento seleccionado:", elemento)
    except ValueError:
        print("Error: Debe ingresar un número entero.")
    except IndexError:
        print("Error: El índice está fuera del rango permitido (0 a 4).")




# EJERCICIO 6 
def calculos_matematicos_interactivo():
    print("CALCULOS MATEMATICOS:")

    while True:
        s = input("INGRESE UN NUMERO PARA RAIZ CUADRADA (>=0) O 'salir' > ").strip().lower()
        if s in ("salir", "exit", "q"):
            break
        try:
            x = float(s)
            if x < 0:
                print("NO SE PUEDE CALCULAR RAIZ DE NEGATIVO. INGRESE >= 0.")
                continue
            raiz = math.sqrt(x)
            print(f"RAIZ({x}) = {raiz:.2f}")
        except ValueError:
            print("ENTRADA NO VALIDA. INTENTE DE NUEVO.")

    while True:
        s = input("INGRESE UN NUMERO PARA ABS (o 'salir') > ").strip().lower()
        if s in ("salir", "exit", "q"):
            break
        try:
            x = float(s)
            a = abs(x)
            print(f"ABS({x}) = {a:.2f}")
        except ValueError:
            print("ENTRADA NO VALIDA. INTENTE DE NUEVO.")

    while True:
        s = input("INGRESE X PARA CALCULAR E^X (o 'salir') > ").strip().lower()
        if s in ("salir", "exit", "q"):
            break
        try:
            x = float(s)
            val = math.exp(x)
            print(f"E^{x} = {val:.2f}")
        except ValueError:
            print("ENTRADA NO VALIDA. INTENTE DE NUEVO.")



# EJERCICIO 7 
def guardar_datos_txt():
    nombre = input("INGRESE NOMBRE > ").strip()
    edad = None
    while True:
        s = input("INGRESE EDAD > ").strip()
        try:
            edad = int(s)
            break
        except ValueError:
            print("EDAD INVALIDA. INGRESE UN ENTERO.")
    linea = f'Nombre: "{nombre}", Edad: "{edad}"\n'
    with open("datos.txt", "a", encoding="utf-8") as f:
        f.write(linea)
    print("DATOS GUARDADOS EN datos.txt")



# EJERCICIO 8 
def leer_datos_txt():
    try:
        with open("datos.txt", "r", encoding="utf-8") as f:
            lineas = f.readlines()
            if not lineas:
                print("EL ARCHIVO datos.txt ESTA VACIO.")
            else:
                print("CONTENIDO DE datos.txt:")
                for i, L in enumerate(lineas, 1):
                    print(f"{i}: {L.rstrip()}")
            print(f"TOTAL REGISTROS: {len(lineas)}")
    except FileNotFoundError:
        print("ARCHIVO datos.txt NO ENCONTRADO.")



# EJERCICIO 9 
def _normalize_text(s: str) -> str:
    
    return unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode("ascii").lower()

def filtrar_usuarios_peruanos():
    ejemplo = [
        {"nombre": "Ana", "edad": 25, "pais": "Perú"},
        {"nombre": "Luis", "edad": 32, "pais": "Argentina"},
        {"nombre": "María", "edad": 29, "pais": "Perú"},
        {"nombre": "Carlos", "edad": 41, "pais": "Chile"}
    ]

    try:
        with open("usuarios.json", "r", encoding="utf-8") as f:
            usuarios = json.load(f)
    except FileNotFoundError:
        with open("usuarios.json", "w", encoding="utf-8") as f:
            json.dump(ejemplo, f, ensure_ascii=False, indent=2)
        usuarios = ejemplo

    peruanos = [u for u in usuarios if _normalize_text(str(u.get("pais", ""))) == "peru"]

    with open("peruanos.json", "w", encoding="utf-8") as f:
        json.dump(peruanos, f, ensure_ascii=False, indent=2)

    print(f"USUARIOS FILTRADOS (pais == 'Peru'): {len(peruanos)}")
    if peruanos:
        print("LISTA PERUANOS:")
        for u in peruanos:
            print(f"- {u.get('nombre')} | Edad: {u.get('edad')}")



# EJERCICIO 10 
def descargar_simulada(url: str) -> str:

    tiempo = random.uniform(0.5, 2.0)
    time.sleep(tiempo)
    return f"OK: {url}"

async def descargar_simulada_async(url: str) -> str:
    tiempo = random.uniform(0.5, 2.0)
    await asyncio.sleep(tiempo)
    return f"OK: {url}"

def medir_threading(urls: List[str]) -> float:
    t0 = time.perf_counter()
    results = []
    with ThreadPoolExecutor(max_workers=20) as ex:
        futures = [ex.submit(descargar_simulada, u) for u in urls]
        for fut in futures:
            results.append(fut.result())
    dur = time.perf_counter() - t0
    return dur

def medir_multiprocessing(urls: List[str]) -> float:
    t0 = time.perf_counter()
    with ProcessPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(descargar_simulada, urls))
    dur = time.perf_counter() - t0
    return dur

async def medir_asyncio(urls: List[str]) -> float:
    t0 = time.perf_counter()
    coros = [descargar_simulada_async(u) for u in urls]
    results = await asyncio.gather(*coros)
    dur = time.perf_counter() - t0
    return dur

def ejercicio_10_ejecutar():
    urls = [f"https://api.fake.com/recurso/{i}" for i in range(50)]
    print("SIMULACION DESCARGA 50 URLS (0.5 - 2.0s CADA UNA)")

    print("EJECUTANDO THREADING...")
    dur_thread = medir_threading(urls)
    print(f"TIEMPO THREADING: {dur_thread:.3f} s")

    print("EJECUTANDO MULTIPROCESAMIENTO...")
    dur_proc = medir_multiprocessing(urls)
    print(f"TIEMPO MULTIPROCESAMIENTO: {dur_proc:.3f} s")

    print("EJECUTANDO ASYNCIO...")
    dur_async = asyncio.run(medir_asyncio(urls))
    print(f"TIEMPO ASYNCIO: {dur_async:.3f} s")

    tiempos = {
        "threading": dur_thread,
        "multiprocessing": dur_proc,
        "asyncio": dur_async
    }
    orden = sorted(tiempos.items(), key=lambda x: x[1])
    mas_rapido = orden[0][0]
    mas_lento = orden[-1][0]
    print("\nRESULTADO COMPARATIVO:")
    print(f"MAS RAPIDO: {mas_rapido} ({tiempos[mas_rapido]:.3f} s)")
    print(f"MAS LENTO: {mas_lento} ({tiempos[mas_lento]:.3f} s)")
    print("\nBREVE EXPLICACION:")
    print("- En threading varias descargas se ejecutan al mismo tiempo," \
    " por eso suele ser rapido cuando las tareas solo esperan.")
    print("- Asyncio tambien funciona bien porque maneja muchas tareas sin" \
    " bloquearse mientras estan en espera.")
    print("- El multiprocesamiento crea varios procesos aparte y eso tiene un " \
    "costo adicional, por eso puede tardar un poco mas en este tipo de trabajo.")




# EJECUCION 
if __name__ == "__main__":
    # EJERCICIO 1
    print("\nEJERCICIO 1")
    p1 = Persona("Krina", 28, "12398678")
    p2 = Persona("Karolay", 19, "81754321")
    p1.presentarse()
    p2.presentarse()

    # EJERCICIO 2 
    print("\nEJERCICIO 2")
    emp = Empleado("Carlos", 1200.0)
    ger = Gerente("Mariana", 3500.0, "Ventas")
    emp.mostrar_info()
    ger.mostrar_info()

    # EJERCICIO 3 
    print("\nEJERCICIO 3")
    while True:
        s = input("CUANTOS LIBROS DESEA INGRESAR? (0 PARA OMITIR) > ").strip()
        try:
            nlib = int(s)
            break
        except ValueError:
            print("ENTRADA INVALIDA. INGRESE UN ENTERO.")
    if nlib > 0:
        libros = []
        for i in range(nlib):
            titulo = input(f"TITULO [{i+1}] > ").strip()
            autor = input(f"AUTOR [{i+1}] > ").strip()
            while True:
                try:
                    paginas = int(input(f"PAGINAS [{i+1}] > ").strip())
                    break
                except ValueError:
                    print("PAGINAS INVALIDAS. INGRESE UN ENTERO.")
            libro = Libro(titulo, autor, paginas)
            libros.append(libro)
        for L in libros:
            print(f"{L.titulo} - {L.autor} - {L.paginas} paginas -> ES EXTENSO? {Libro.es_extenso(L)}")
    else:
        print("OMITIENDO EJERCICIO 3")

    # EJERCICIO 4 
    print("\nEJERCICIO 4")
    v = pedir_entero_interactivo("INGRESE UN ENTERO > ")
    print(f"ENTERO INGRESADO: {v} | CUADRADO: {v*v}")

    # EJERCICIO 5
    print("\nEJERCICIO 5")
    ejercicio_5()


    # EJERCICIO 6 
    print("\nEJERCICIO 6")
    calculos_matematicos_interactivo()

    # EJERCICIO 7 
    print("\nEJERCICIO 7")
    guardar_datos_txt()

    # EJERCICIO 8 
    print("\nEJERCICIO 8")
    leer_datos_txt()

    # EJERCICIO 9 
    print("\nEJERCICIO 9")
    filtrar_usuarios_peruanos()

    # EJERCICIO 10 
    print("\nEJERCICIO 10 ")
    s = input("DESEA EJECUTAR LA SIMULACION DE DESCARGAS AHORA? (s/n) > ").strip().lower()
    if s in ("s", "si", "y", "yes"):
        ejercicio_10_ejecutar()
    else:
        print("EJECUCION FINALIZADA.")
