import tkinter as tk
from tkinter import messagebox, simpledialog
import os
import shutil


def abrir_explorador():
    ruta_actual = [os.path.expanduser("~")]

    ventana = tk.Toplevel()
    ventana.title("Explorador de Archivos")
    ventana.geometry("620x500")
    ventana.config(bg="#1a1a2e")

    # Título
    tk.Label(
        ventana,
        text="📁 Explorador de Archivos",
        font=("Arial", 14, "bold"),
        bg="#1a1a2e",
        fg="#4ecca3"
    ).pack(pady=10)

    # Ruta actual
    label_ruta = tk.Label(
        ventana,
        text=ruta_actual[0],
        font=("Courier", 9),
        bg="#0f3460",
        fg="#a0d8ef",
        anchor="w",
        padx=10
    )
    label_ruta.pack(fill="x", padx=10, pady=(0, 5))

    # Lista con scrollbar
    frame_lista = tk.Frame(ventana, bg="#16213e", bd=2, relief="sunken")
    frame_lista.pack(padx=10, pady=5, fill="both", expand=True)

    scroll = tk.Scrollbar(frame_lista)
    scroll.pack(side=tk.RIGHT, fill=tk.Y)

    lista = tk.Listbox(
        frame_lista,
        bg="#16213e",
        fg="#e0e0e0",
        selectbackground="#4ecca3",
        selectforeground="#1a1a2e",
        font=("Courier", 10),
        yscrollcommand=scroll.set,
        bd=0,
        highlightthickness=0
    )
    lista.pack(side=tk.LEFT, fill="both", expand=True)
    scroll.config(command=lista.yview)

    def listar():
        lista.delete(0, tk.END)
        label_ruta.config(text=ruta_actual[0])
        try:
            archivos = os.listdir(ruta_actual[0])
            if not archivos:
                lista.insert(tk.END, "  (carpeta vacía)")
            else:
                for archivo in sorted(archivos):
                    ruta = os.path.join(ruta_actual[0], archivo)
                    icono = "📂 " if os.path.isdir(ruta) else "📄 "
                    lista.insert(tk.END, f"  {icono}{archivo}")
        except PermissionError:
            lista.insert(tk.END, "  ⛔ Sin permisos para esta carpeta")

    def subir():
        ruta_actual[0] = os.path.dirname(ruta_actual[0])
        listar()

    def abrir_carpeta():
        seleccion = lista.curselection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona un elemento primero")
            return
        nombre = lista.get(seleccion[0]).strip().lstrip("📂📄 ")
        nueva_ruta = os.path.join(ruta_actual[0], nombre)
        if os.path.isdir(nueva_ruta):
            ruta_actual[0] = nueva_ruta
            listar()
        else:
            messagebox.showinfo("Info", f"'{nombre}' no es una carpeta")

    def cambiar_carpeta():
        nueva = simpledialog.askstring("Cambiar carpeta", "Escribe la ruta:")
        if nueva and os.path.isdir(nueva):
            ruta_actual[0] = nueva
            listar()
        elif nueva:
            messagebox.showerror("Error", "Ruta no válida")

    def crear_archivo():
        nombre = simpledialog.askstring("Crear archivo", "Nombre del nuevo archivo:")
        if nombre:
            ruta = os.path.join(ruta_actual[0], nombre)
            try:
                open(ruta, "w").close()
                messagebox.showinfo("✅ Éxito", f"Archivo '{nombre}' creado")
                listar()
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def eliminar():
        seleccion = lista.curselection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona un elemento primero")
            return
        nombre = lista.get(seleccion[0]).strip().lstrip("📂📄 ")
        ruta = os.path.join(ruta_actual[0], nombre)
        if messagebox.askyesno("Confirmar", f"¿Eliminar '{nombre}'?"):
            try:
                if os.path.isfile(ruta):
                    os.remove(ruta)
                else:
                    shutil.rmtree(ruta)
                messagebox.showinfo("✅ Éxito", f"'{nombre}' eliminado")
                listar()
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def btn(parent, texto, comando, color):
        return tk.Button(
            parent, text=texto, command=comando,
            bg=color, fg="#1a1a2e", width=14,
            font=("Arial", 9, "bold"), relief="flat",
            activebackground="#ffffff", cursor="hand2", bd=0
        )

    # Fila de botones 1
    frame_btn1 = tk.Frame(ventana, bg="#1a1a2e")
    frame_btn1.pack(pady=4)
    btn(frame_btn1, "⬆ Subir nivel",    subir,          "#4ecca3").grid(row=0, column=0, padx=4)
    btn(frame_btn1, "🔄 Actualizar",     listar,         "#a78bfa").grid(row=0, column=1, padx=4)
    btn(frame_btn1, "📂 Abrir carpeta",  abrir_carpeta,  "#f5a623").grid(row=0, column=2, padx=4)

    # Fila de botones 2
    frame_btn2 = tk.Frame(ventana, bg="#1a1a2e")
    frame_btn2.pack(pady=4)
    btn(frame_btn2, "➕ Crear archivo",  crear_archivo,  "#4ecca3").grid(row=0, column=0, padx=4)
    btn(frame_btn2, "📌 Cambiar ruta",   cambiar_carpeta,"#a78bfa").grid(row=0, column=1, padx=4)
    btn(frame_btn2, "🗑 Eliminar",       eliminar,       "#e94560").grid(row=0, column=2, padx=4)

    listar()