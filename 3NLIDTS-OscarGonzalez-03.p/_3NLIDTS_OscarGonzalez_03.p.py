import tkinter as tk
from tkinter import ttk, messagebox

def limpiar():
    tbCelsius.delete(0, tk.END)
    tbFahrenheit.delete(0, tk.END)
    tbKelvin.delete(0, tk.END)
    messagebox.showinfo(message="Limpiando campos", title="Boton limpiar")

def calcular():
    if tbCelsius.get() or tbFahrenheit.get() or tbKelvin.get():
        try:
            if tbCelsius.get():
                ce = float(tbCelsius.get())
                fa = (ce * 9 / 5) + 32
                kel = ce + 273.15
                tbFahrenheit.delete(0, tk.END)
                tbFahrenheit.insert(0, str(round(fa, 2)))
                tbKelvin.delete(0, tk.END)
                tbKelvin.insert(0, str(round(kel, 2)))

            elif tbFahrenheit.get():
                fa = float(tbFahrenheit.get())
                ce = (fa - 32) * 5 / 9
                kel = ce + 273.15
                tbCelsius.delete(0, tk.END)
                tbCelsius.insert(0, str(round(ce, 2)))
                tbKelvin.delete(0, tk.END)
                tbKelvin.insert(0, str(round(kel, 2)))

            elif tbKelvin.get():
                ke = float(tbKelvin.get())
                ce = ke - 273.15
                fa = (ce * 9 / 5) + 32
                tbCelsius.delete(0, tk.END)
                tbCelsius.insert(0, str(round(ce, 2)))
                tbFahrenheit.delete(0, tk.END)
                tbFahrenheit.insert(0, str(round(fa, 2)))

            messagebox.showinfo("Resultado", "Conversion exitosa")
        except ValueError:
            messagebox.showerror("Error", "Ingresa un numero valido")

# Ventana principal
ventana = tk.Tk()
ventana.title("Conversor de Temperaturas")
ventana.geometry("360x320")
ventana.configure(bg="#1e1e2f")

# Estilos personalizados
style = ttk.Style()
style.theme_use("clam")

style.configure("TLabel",
    background="#1e1e2f",
    foreground="#ffffff",
    font=("Verdana", 10, "bold")
)

style.configure("TEntry",
    fieldbackground="#2e2e3e",
    foreground="#ffffff",
    borderwidth=2,
    relief="flat",
    font=("Verdana", 10)
)

style.map("TEntry",
    fieldbackground=[("active", "#3e3e5e")]
)

style.configure("TButton",
    background="#00bcd4",
    foreground="#ffffff",
    font=("Verdana", 10, "bold"),
    padding=6,
    borderwidth=0
)

style.map("TButton",
    background=[("active", "#0097a7")]
)

# Etiquetas
ttk.Label(ventana, text="Celsius").grid(row=0, column=0, padx=10, pady=10, sticky="e")
ttk.Label(ventana, text="Fahrenheit").grid(row=1, column=0, padx=10, pady=10, sticky="e")
ttk.Label(ventana, text="Kelvin").grid(row=2, column=0, padx=10, pady=10, sticky="e")

# Entradas
tbCelsius = ttk.Entry(ventana, width=22)
tbFahrenheit = ttk.Entry(ventana, width=22)
tbKelvin = ttk.Entry(ventana, width=22)

tbCelsius.grid(row=0, column=1, padx=10, pady=10)
tbFahrenheit.grid(row=1, column=1, padx=10, pady=10)
tbKelvin.grid(row=2, column=1, padx=10, pady=10)

# Botones
ttk.Button(ventana, text="Calcular", command=calcular).grid(row=3, column=1, pady=15)
ttk.Button(ventana, text="Limpiar", command=limpiar).grid(row=4, column=1)

ventana.mainloop()

