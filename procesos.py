import tkinter as tk
from tkinter import messagebox, simpledialog
import psutil


def abrir_procesos():
    ventana = tk.Toplevel()
    ventana.title("Gestión de Procesos")
    ventana.geometry("720x520")
    ventana.config(bg="#1a1a2e")

    tk.Label(
        ventana,
        text="⚙️ Gestión de Procesos",
        font=("Arial", 14, "bold"),
        bg="#1a1a2e",
        fg="#f5a623"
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
        font=("Courier", 9),
        yscrollcommand=scroll.set,
        state="disabled",
        bd=0,
        highlightthickness=0
    )
    texto.pack(side=tk.LEFT, fill="both", expand=True)
    scroll.config(command=texto.yview)

    # Colores por tag
    texto.tag_config("encabezado", foreground="#f5a623", font=("Courier", 9, "bold"))
    texto.tag_config("linea",      foreground="#a0d8ef")
    texto.tag_config("error",      foreground="#e94560")

    def listar():
        texto.config(state="normal")
        texto.delete("1.0", tk.END)
        texto.insert(tk.END, f"  {'PID':<8} {'NOMBRE':<28} {'CPU%':<8} {'MEM%'}\n", "encabezado")
        texto.insert(tk.END, "  " + "─" * 55 + "\n", "encabezado")
        try:
            procesos = sorted(
                psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']),
                key=lambda p: p.info['pid']
            )
            for proc in procesos:
                try:
                    pid    = proc.info['pid']
                    nombre = proc.info['name'][:26]
                    cpu    = f"{proc.info['cpu_percent']:.1f}%"
                    mem    = f"{proc.info['memory_percent']:.1f}%"
                    texto.insert(tk.END, f"  {pid:<8} {nombre:<28} {cpu:<8} {mem}\n", "linea")
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
        except Exception as e:
            texto.insert(tk.END, f"  Error: {e}\n", "error")
        texto.config(state="disabled")

    def terminar():
        pid_str = simpledialog.askstring("Terminar proceso", "Ingresa el PID a terminar:")
        if pid_str is None:
            return
        if not pid_str.strip().isdigit():
            messagebox.showerror("Error", "Ingresa un PID válido (número entero)")
            return
        pid = int(pid_str.strip())
        try:
            proc = psutil.Process(pid)
            nombre = proc.name()
            if messagebox.askyesno("Confirmar", f"¿Terminar '{nombre}' (PID {pid})?"):
                proc.kill()
                messagebox.showinfo("✅ Éxito", f"Proceso {pid} terminado")
                listar()
        except psutil.NoSuchProcess:
            messagebox.showerror("Error", f"No existe el proceso con PID {pid}")
        except psutil.AccessDenied:
            messagebox.showerror("Error", f"Sin permisos para terminar el PID {pid}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def btn(parent, texto_btn, comando, color):
        return tk.Button(
            parent, text=texto_btn, command=comando,
            bg=color, fg="#1a1a2e", width=20,
            font=("Arial", 9, "bold"), relief="flat",
            activebackground="#ffffff", cursor="hand2", bd=0
        )

    frame_btn = tk.Frame(ventana, bg="#1a1a2e")
    frame_btn.pack(pady=10)
    btn(frame_btn, "🔄 Listar procesos",    listar,   "#f5a623").grid(row=0, column=0, padx=8)
    btn(frame_btn, "🛑 Terminar proceso",   terminar, "#e94560").grid(row=0, column=1, padx=8)

    listar()