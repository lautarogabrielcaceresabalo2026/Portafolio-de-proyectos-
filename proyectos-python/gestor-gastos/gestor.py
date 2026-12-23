import tkinter as tk
from tkinter import ttk, messagebox


# 1. Creamos la ventana principal
ventana = tk.Tk()
ventana.title("LOGITEK - Gestor de contactos")
ventana.geometry("700x550")
ventana.configure(bg="#202020")

# 2. Campos de texto
entrada_nombre = tk.Entry(ventana, width=35)
entrada_telefono = tk.Entry(ventana, width=35)
entrada_correo = tk.Entry(ventana, width=35)

entrada_nombre.pack(pady=5)
entrada_telefono.pack(pady=5)
entrada_correo.pack(pady=5)

# 3. Tabla para mostrar los contactos
tabla = ttk.Treeview(
    ventana,
    columns=("nombre", "telefono", "correo"),
    show="headings"
)

tabla.heading("nombre", text="Nombre")
tabla.heading("telefono", text="Teléfono")
tabla.heading("correo", text="Correo")

tabla.column("nombre", width=180)
tabla.column("telefono", width=250)
tabla.column("correo", width=250)

tabla.pack(padx=15, pady=20, fill="x")

# 4. Lista donde se guardarán los contactos
contactos = []

# 5. Función para validar y registrar el contacto
def agregar_contacto():
    nombre = entrada_nombre.get().strip()
    telefono = entrada_telefono.get().strip()
    correo = entrada_correo.get().strip().lower()

    # Validar campos vacíos
    if nombre == "" or telefono == "" or correo == "":
        messagebox.showwarning(
            "Campos vacíos",
            "Completa todos los campos"
        )
        return

    # 1era Validación: teléfono de 10 dígitos numéricos
    if not telefono.isdigit() or len(telefono) != 10:
        messagebox.showwarning(
            "Teléfono inválido",
            "El teléfono debe tener 10 dígitos"
        )
        return

    # 2da Validación: formato básico de correo
    if "@" not in correo or "." not in correo:
        messagebox.showwarning(
            "Correo inválido",
            "Ingresa un correo electrónico válido"
        )
        return

    # Evitar contactos duplicados
    for contacto in contactos:
        if (
            contacto["telefono"] == telefono
            or contacto["correo"] == correo
        ):
            messagebox.showwarning(
                "Contacto duplicado",
                "Este teléfono o correo ya está registrado"
            )
            return

    # Si todo está correcto, registramos el contacto
    contacto = {
        "nombre": nombre,
        "telefono": telefono,
        "correo": correo
    }
    contactos.append(contacto)

    tabla.insert(
        "",
        tk.END,
        values=(nombre, telefono, correo)
    )

    messagebox.showinfo(
        "Registro exitoso",
        "El contacto se agregó correctamente"
    )

    entrada_nombre.delete(0, tk.END)
    entrada_telefono.delete(0, tk.END)
    entrada_correo.delete(0, tk.END)

# 6. Botón e inicio de la aplicación
boton = tk.Button(
    ventana,
    text="Agregar contacto",
    font=("Arial", 12, "bold"),
    bg="#00CC88",
    command=agregar_contacto
)
boton.pack(pady=10)

ventana.mainloop()