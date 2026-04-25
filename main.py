import tkinter as tk
from explorador import abrir_explorador
from procesos import abrir_procesos
from shell import abrir_shell
from sistema import abrir_sistema


ventana = tk.Tk()
ventana.title("Mini Sistema Operativo")
ventana.geometry("400x380")
ventana.config(bg="#1a1a2e")
ventana.resizable(False, False)


titulo = tk.Label(
    ventana,
    text="🖥️ Mini Sistema Operativo",
    font=("Arial", 16, "bold"),
    bg="#1a1a2e",
    fg="#e94560"
)
titulo.pack(pady=15)

subtitulo = tk.Label(
    ventana,
    text="Selecciona un módulo",
    font=("Arial", 9),
    bg="#1a1a2e",
    fg="#a0a0c0"
)
subtitulo.pack(pady=(0, 15))


botones = [
    ("📁  Explorador de Archivos", abrir_explorador, "#16213e", "#0f3460", "#4ecca3"),
    ("⚙️  Gestión de Procesos",    abrir_procesos,   "#16213e", "#0f3460", "#f5a623"),
    ("💻  Shell Educativa",        abrir_shell,      "#16213e", "#0f3460", "#e94560"),
    ("📊  Información del Sistema",abrir_sistema,    "#16213e", "#0f3460", "#a78bfa"),
]

for texto, comando, bg, abg, fg in botones:
    tk.Button(
        ventana,
        text=texto,
        command=comando,
        width=28,
        height=2,
        bg=bg,
        fg=fg,
        font=("Arial", 10, "bold"),
        relief="flat",
        activebackground=abg,
        activeforeground=fg,
        cursor="hand2",
        bd=0
    ).pack(pady=6)


tk.Label(
    ventana,
    text="Proyecto Final",
    font=("Arial", 8),
    bg="#1a1a2e",
    fg="#555577"
).pack(side="bottom", pady=10)

ventana.mainloop()