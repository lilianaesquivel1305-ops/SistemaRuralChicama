import tkinter as tk
from tkinter import ttk, messagebox
from .repositorio import ErrorRepositorio

class VentanaPrincipal:
    """Vista Tkinter: eventos de botones llaman al servicio de aplicación."""
    def __init__(self, servicio):
        self.servicio = servicio
        self.root = tk.Tk()
        self.root.title("SistemaRural-PE | Gestión de salud")
        self.root.geometry("940x620")
        self.root.minsize(780, 520)
        self._construir()

    def _construir(self):
        marco = ttk.Frame(self.root, padding=18)
        marco.pack(fill="both", expand=True)
        ttk.Label(marco, text="SistemaRural-PE", font=("Segoe UI", 22, "bold")).pack(anchor="w")
        ttk.Label(marco, text="Gestión demostrativa de pacientes y atenciones · Datos ficticios",
                  foreground="#52616b").pack(anchor="w", pady=(0,14))

        form = ttk.LabelFrame(marco, text="Registrar paciente", padding=10)
        form.pack(fill="x")
        self.campos = {}
        etiquetas = [("Código","codigo"),("Nombre ficticio","nombre"),("Nacimiento AAAA-MM-DD","nacimiento"),("Celular ficticio","celular")]
        for i,(texto,clave) in enumerate(etiquetas):
            ttk.Label(form,text=texto).grid(row=0,column=i,sticky="w",padx=5)
            entrada=ttk.Entry(form,width=22)
            entrada.grid(row=1,column=i,sticky="ew",padx=5,pady=5)
            self.campos[clave]=entrada
        ttk.Button(form,text="Registrar",command=self.registrar).grid(row=1,column=4,padx=8)
        for i in range(4): form.columnconfigure(i,weight=1)

        buscar = ttk.Frame(marco)
        buscar.pack(fill="x",pady=12)
        ttk.Label(buscar,text="Buscar por código, nombre o celular:").pack(side="left")
        self.consulta=ttk.Entry(buscar,width=32)
        self.consulta.pack(side="left",padx=8)
        ttk.Button(buscar,text="Buscar",command=self.buscar).pack(side="left")
        ttk.Button(buscar,text="Mostrar todos",command=self.actualizar).pack(side="left",padx=6)

        self.tabla=ttk.Treeview(marco,columns=("codigo","nombre","nacimiento","celular"),show="headings",height=12)
        for col,titulo,ancho in [("codigo","Código",100),("nombre","Nombre ficticio",260),("nacimiento","Nacimiento",130),("celular","Celular ficticio",150)]:
            self.tabla.heading(col,text=titulo); self.tabla.column(col,width=ancho)
        self.tabla.pack(fill="both",expand=True)
        barra=ttk.Frame(marco); barra.pack(fill="x",pady=10)
        ttk.Button(barra,text="Registrar atención al seleccionado",command=self.atender).pack(side="left")
        self.estado=ttk.Label(barra,text="")
        self.estado.pack(side="right")
        self.actualizar()

    def _mostrar(self, pacientes):
        self.tabla.delete(*self.tabla.get_children())
        for p in pacientes:
            self.tabla.insert("","end",values=(p.codigo,p.nombre,p.nacimiento,p.celular))
        r=self.servicio.resumen()
        self.estado.config(text=f"{r['pacientes']} pacientes · {r['atenciones']} atenciones")

    def actualizar(self):
        try: self._mostrar(self.servicio.listar_pacientes())
        except (ValueError, ErrorRepositorio) as exc: messagebox.showerror("Error",str(exc))

    def registrar(self):
        try:
            p=self.servicio.registrar_paciente(*(self.campos[k].get() for k in ("codigo","nombre","nacimiento","celular")))
            messagebox.showinfo("Registro",f"Paciente {p.codigo} registrado.")
            for e in self.campos.values(): e.delete(0,"end")
            self.actualizar()
        except (ValueError, ErrorRepositorio) as exc: messagebox.showerror("No se pudo registrar",str(exc))

    def buscar(self):
        try: self._mostrar(self.servicio.buscar(self.consulta.get()))
        except (ValueError, ErrorRepositorio) as exc: messagebox.showerror("Búsqueda",str(exc))

    def atender(self):
        seleccion=self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Atención","Selecciona un paciente de la tabla.")
            return
        codigo=self.tabla.item(seleccion[0],"values")[0]
        ventana=tk.Toplevel(self.root); ventana.title(f"Nueva atención · {codigo}"); ventana.resizable(False,False)
        campos={}
        for i,(titulo,clave) in enumerate([("Fecha AAAA-MM-DD","fecha"),("Diagnóstico ficticio","diagnostico"),("Tratamiento","tratamiento"),("Observaciones","observaciones")]):
            ttk.Label(ventana,text=titulo).grid(row=i,column=0,padx=10,pady=6,sticky="w")
            e=ttk.Entry(ventana,width=42); e.grid(row=i,column=1,padx=10,pady=6); campos[clave]=e
        def guardar():
            try:
                a=self.servicio.registrar_atencion(codigo,campos["fecha"].get(),campos["diagnostico"].get(),campos["tratamiento"].get(),campos["observaciones"].get())
                messagebox.showinfo("Atención",f"Atención registrada para {codigo}.")
                ventana.destroy(); self.actualizar()
            except (ValueError, ErrorRepositorio) as exc: messagebox.showerror("No se pudo guardar",str(exc))
        ttk.Button(ventana,text="Guardar atención",command=guardar).grid(row=4,column=1,pady=10,sticky="e")

    def ejecutar(self):
        self.root.mainloop()
