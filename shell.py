import tkinter as tk
from tkinter import filedialog
import subprocess


def abrir_shell():
    ventana = tk.Toplevel()
    ventana.title("Shell Educativa")
    ventana.geometry("720x520")
    ventana.config(bg="#1a1a2e")

    tk.Label(
        ventana,
        text="💻 Shell Educativa",
        font=("Arial", 14, "bold"),
        bg="#1a1a2e",
        fg="#e94560"
    ).pack(pady=10)

    # Terminal
    frame = tk.Frame(ventana, bg="#000000", bd=2, relief="sunken")
    frame.pack(padx=10, pady=5, fill="both", expand=True)

    scroll = tk.Scrollbar(frame)
    scroll.pack(side=tk.RIGHT, fill=tk.Y)

    salida = tk.Text(
        frame,
        bg="#0d0d0d",
        fg="#00ff88",
        font=("Courier", 10),
        insertbackground="white",
        yscrollcommand=scroll.set,
        state="disabled",
        bd=0,
        highlightthickness=0
    )
    salida.pack(side=tk.LEFT, fill="both", expand=True)
    scroll.config(command=salida.yview)

    salida.tag_config("prompt",    foreground="#e94560",  font=("Courier", 10, "bold"))
    salida.tag_config("salida",    foreground="#00ff88")
    salida.tag_config("error",     foreground="#ff4444")
    salida.tag_config("info",      foreground="#a78bfa")

    # Campo de entrada
    frame_entrada = tk.Frame(ventana, bg="#16213e", pady=6)
    frame_entrada.pack(fill="x", padx=10, pady=4)

    tk.Label(
        frame_entrada,
        text="Comando:",
        bg="#16213e",
        fg="#e94560",
        font=("Arial", 10, "bold")
    ).pack(side=tk.LEFT, padx=(8, 4))

    entrada = tk.Entry(
        frame_entrada,
        bg="#0d0d0d",
        fg="#00ff88",
        font=("Courier", 10),
        insertbackground="#00ff88",
        relief="flat",
        bd=4
    )
    entrada.pack(side=tk.LEFT, fill="x", expand=True, padx=(0, 8))

    def escribir(texto, tag="salida"):
        salida.config(state="normal")
        salida.insert(tk.END, texto, tag)
        salida.see(tk.END)
        salida.config(state="disabled")

    def ejecutar():
        comando = entrada.get().strip()
        if not comando:
            return
        escribir(f"$ {comando}\n", "prompt")
        try:
            resultado = subprocess.run(
                comando, shell=True,
                capture_output=True, text=True, timeout=10
            )
            if resultado.stdout:
                escribir(resultado.stdout, "salida")
            if resultado.stderr:
                escribir(resultado.stderr, "error")
            if not resultado.stdout and not resultado.stderr:
                escribir("[Sin salida]\n", "info")
        except subprocess.TimeoutExpired:
            escribir("[Tiempo agotado]\n", "error")
        except Exception as e:
            escribir(f"Error: {e}\n", "error")
        escribir("\n")
        entrada.delete(0, tk.END)

    def cargar_script():
        ruta = filedialog.askopenfilename(
            title="Seleccionar script",
            filetypes=[("Scripts de shell", "*.sh"), ("Todos", "*.*")]
        )
        if ruta:
            entrada.delete(0, tk.END)
            entrada.insert(0, f"bash {ruta}")

    def limpiar():
        salida.config(state="normal")
        salida.delete("1.0", tk.END)
        salida.config(state="disabled")

    entrada.bind("<Return>", lambda e: ejecutar())

    escribir("Bienvenido a la Shell Educativa\n", "info")
    escribir("Escribe un comando y presiona Enter o haz clic en Ejecutar\n\n", "info")

    def btn(parent, texto, comando, color):
        return tk.Button(
            parent, text=texto, command=comando,
            bg=color, fg="#1a1a2e", width=16,
            font=("Arial", 9, "bold"), relief="flat",
            activebackground="#ffffff", cursor="hand2", bd=0
        )

    frame_btn = tk.Frame(ventana, bg="#1a1a2e")
    frame_btn.pack(pady=8)
    btn(frame_btn, "▶ Ejecutar",       ejecutar,      "#4ecca3").grid(row=0, column=0, padx=6)
    btn(frame_btn, "📂 Cargar script", cargar_script, "#a78bfa").grid(row=0, column=1, padx=6)
    btn(frame_btn, "🧹 Limpiar",       limpiar,       "#e94560").grid(row=0, column=2, padx=6)