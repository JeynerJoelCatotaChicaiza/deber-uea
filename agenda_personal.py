import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import json
import os

ARCHIVO = "eventos.json"

# =========================
# FUNCIONES PARA GUARDAR
# =========================

def guardar_eventos():
    eventos = []
    for item in tree.get_children():
        eventos.append(tree.item(item)["values"])

    with open(ARCHIVO, "w") as archivo:
        json.dump(eventos, archivo)


def cargar_eventos():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r") as archivo:
            eventos = json.load(archivo)

            for evento in eventos:
                tree.insert("", "end", values=evento)

# =========================
# FUNCIONES DE LA AGENDA
# =========================

def agregar_evento():
    fecha = calendario.get()
    hora = entry_hora.get()
    desc = entry_desc.get()

    if fecha == "" or hora == "" or desc == "":
        messagebox.showwarning("Error", "Complete todos los campos")
        return

    tree.insert("", "end", values=(fecha, hora, desc))

    guardar_eventos()

    entry_hora.delete(0, tk.END)
    entry_desc.delete(0, tk.END)


def eliminar_evento():
    seleccionado = tree.selection()

    if not seleccionado:
        messagebox.showwarning("Aviso", "Seleccione un evento")
        return

    confirmar = messagebox.askyesno("Confirmar", "¿Desea eliminar el evento?")

    if confirmar:
        tree.delete(seleccionado)
        guardar_eventos()

# =========================
# VENTANA PRINCIPAL
# =========================

ventana = tk.Tk()
ventana.title("Agenda Personal")
ventana.geometry("600x400")

# =========================
# LISTA DE EVENTOS
# =========================

frame_lista = tk.Frame(ventana)
frame_lista.pack(pady=10)

columnas = ("Fecha", "Hora", "Descripción")

tree = ttk.Treeview(frame_lista, columns=columnas, show="headings")

tree.heading("Fecha", text="Fecha")
tree.heading("Hora", text="Hora")
tree.heading("Descripción", text="Descripción")

tree.column("Fecha", width=100)
tree.column("Hora", width=80)
tree.column("Descripción", width=300)

tree.pack()

# =========================
# ENTRADA DE DATOS
# =========================

frame_entrada = tk.Frame(ventana)
frame_entrada.pack(pady=10)

tk.Label(frame_entrada, text="Fecha:").grid(row=0, column=0, padx=5, pady=5)

calendario = DateEntry(frame_entrada, width=12)
calendario.grid(row=0, column=1, padx=5)

tk.Label(frame_entrada, text="Hora:").grid(row=0, column=2, padx=5)

entry_hora = tk.Entry(frame_entrada)
entry_hora.grid(row=0, column=3, padx=5)

tk.Label(frame_entrada, text="Descripción:").grid(row=1, column=0, padx=5)

entry_desc = tk.Entry(frame_entrada, width=40)
entry_desc.grid(row=1, column=1, columnspan=3, padx=5)

# =========================
# BOTONES
# =========================

frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=10)

btn_agregar = tk.Button(frame_botones, text="Agregar Evento", command=agregar_evento)
btn_agregar.grid(row=0, column=0, padx=10)

btn_eliminar = tk.Button(frame_botones, text="Eliminar Evento Seleccionado", command=eliminar_evento)
btn_eliminar.grid(row=0, column=1, padx=10)

btn_salir = tk.Button(frame_botones, text="Salir", command=ventana.quit)
btn_salir.grid(row=0, column=2, padx=10)

# Cargar eventos guardados
cargar_eventos()

# Ejecutar aplicación
ventana.mainloop()