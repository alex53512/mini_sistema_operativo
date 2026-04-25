import tkinter as tk
import os
import platform
import shutil
import psutil


def abrir_sistema():
    ventana = tk.Toplevel()
    ventana.title("Información del Sistema")
    ventana.geometry("620x500")
    ventana.config(bg="#1a1a2e")

    tk.Label(
        ventana,
        text="📊 Información del Sistema",
        font=("Arial", 14, "bold"),
        bg="#1a1a2e",
        fg="#a78bfa"
    ).pack(pady=10)

    # Área de texto
    frame = tk.Frame(ventana, bg="#16213e", bd=2, relief="sunken")
    frame.pack(padx=10, pady=5, fill="both", expand=True)

    scroll = tk.Scrollbar(frame)
    scroll.pack(side=tk.RIGHT, fill=tk.Y)

    texto = tk.Text(
        frame,
        bg="#16213e",
        fg="#e0e0e0",
        font=("Courier", 10),
        yscrollcommand=scroll.set,
        state="disabled",
        bd=0,
        highlightthickness=0
    )
    texto.pack(side=tk.LEFT, fill="both", expand=True)
    scroll.config(command=texto.yview)

    texto.tag_config("titulo",  foreground="#a78bfa", font=("Courier", 10, "bold"))
    texto.tag_config("clave",   foreground="#f5a623")
    texto.tag_config("valor",   foreground="#e0e0e0")
    texto.tag_config("sep",     foreground="#444466")

    def escribir(contenido):
        texto.config(state="normal")
        texto.delete("1.0", tk.END)
        for linea in contenido:
            texto.insert(tk.END, linea[0], linea[1])
        texto.config(state="disabled")

    def info_usuario():
        try:
            usuario = os.getlogin()
        except Exception:
            usuario = os.environ.get("USER", "desconocido")
        escribir([
            ("=== INFORMACIÓN DE USUARIO ===\n\n", "titulo"),
            ("  Usuario   : ", "clave"), (f"{usuario}\n",                             "valor"),
            ("  Directorio: ", "clave"), (f"{os.path.expanduser('~')}\n",             "valor"),
            ("  Shell     : ", "clave"), (f"{os.environ.get('SHELL','N/A')}\n",       "valor"),
            ("  User ID   : ", "clave"), (f"{os.getuid() if hasattr(os,'getuid') else 'N/A'}\n", "valor"),
        ])

    def info_disco():
        uso = shutil.disk_usage("/")
        ram = psutil.virtual_memory()
        cpu_porc = psutil.cpu_percent(interval=1)
        nucleos  = psutil.cpu_count()
        escribir([
            ("=== DISCO, MEMORIA Y CPU ===\n\n", "titulo"),
            ("  ── Disco ──────────────────────\n", "sep"),
            ("  Total  : ", "clave"), (f"{uso.total/(1024**3):.2f} GB\n",  "valor"),
            ("  Usado  : ", "clave"), (f"{uso.used/(1024**3):.2f} GB\n",   "valor"),
            ("  Libre  : ", "clave"), (f"{uso.free/(1024**3):.2f} GB\n",   "valor"),
            ("  Uso    : ", "clave"), (f"{uso.used/uso.total*100:.1f}%\n\n","valor"),
            ("  ── RAM ────────────────────────\n", "sep"),
            ("  Total  : ", "clave"), (f"{ram.total/(1024**3):.2f} GB\n",  "valor"),
            ("  Usada  : ", "clave"), (f"{ram.used/(1024**3):.2f} GB\n",   "valor"),
            ("  Libre  : ", "clave"), (f"{ram.available/(1024**3):.2f} GB\n","valor"),
            ("  Uso    : ", "clave"), (f"{ram.percent}%\n\n",               "valor"),
            ("  ── CPU ────────────────────────\n", "sep"),
            ("  Núcleos: ", "clave"), (f"{nucleos}\n",                      "valor"),
            ("  Uso    : ", "clave"), (f"{cpu_porc}%\n",                   "valor"),
        ])

    def info_plataforma():
        try:
            kernel = os.popen("uname -v").read().strip()
        except Exception:
            kernel = "N/A"
        escribir([
            ("=== PLATAFORMA Y PYTHON ===\n\n", "titulo"),
            ("  ── Sistema Operativo ──────────\n", "sep"),
            ("  Sistema      : ", "clave"), (f"{platform.system()}\n",                    "valor"),
            ("  Versión SO   : ", "clave"), (f"{platform.release()}\n",                   "valor"),
            ("  Arquitectura : ", "clave"), (f"{platform.machine()}\n",                   "valor"),
            ("  Procesador   : ", "clave"), (f"{platform.processor() or 'N/A'}\n",        "valor"),
            ("  Nodo         : ", "clave"), (f"{platform.node()}\n\n",                    "valor"),
            ("  ── Python ──────────────────────\n", "sep"),
            ("  Versión      : ", "clave"), (f"{platform.python_version()}\n",            "valor"),
            ("  Implementac. : ", "clave"), (f"{platform.python_implementation()}\n",     "valor"),
            ("  Compilador   : ", "clave"), (f"{platform.python_compiler()}\n\n",         "valor"),
            ("  ── Kernel ──────────────────────\n", "sep"),
            ("  ",                "sep"),   (f"{kernel}\n",                                "valor"),
        ])

    def btn(parent, texto, comando, color):
        return tk.Button(
            parent, text=texto, command=comando,
            bg=color, fg="#1a1a2e", width=18,
            font=("Arial", 9, "bold"), relief="flat",
            activebackground="#ffffff", cursor="hand2", bd=0
        )

    frame_btn = tk.Frame(ventana, bg="#1a1a2e")
    frame_btn.pack(pady=10)
    btn(frame_btn, "👤 Info Usuario",   info_usuario,    "#4ecca3").grid(row=0, column=0, padx=6)
    btn(frame_btn, "💾 Disco y RAM",    info_disco,      "#f5a623").grid(row=0, column=1, padx=6)
    btn(frame_btn, "🖥️ Plataforma",     info_plataforma, "#a78bfa").grid(row=0, column=2, padx=6)

    info_plataforma()