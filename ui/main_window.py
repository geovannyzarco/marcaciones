import os
import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
from tkinter import messagebox

from core.parser import leer_marcaciones
from services.importar_marcaciones import importar_marcaciones as importar_marcaciones_servicio
from services.empleado_service import obtener_empleados, crear_empleado, actualizar_empleado


class MainWindow:

    def __init__(self):
        self.archivo = ""
        self.columnas_detectadas = []
        self.datos_preview = []
        self.root = tk.Tk()
        self.root.title("Sistema de Marcaciones")
        self.root.geometry("1100x700")

        self.crear_menu()
        self.crear_controles()

    def crear_menu(self):
        menu_principal = tk.Menu(self.root)

        empleado_menu = tk.Menu(menu_principal, tearoff=0)
        empleado_menu.add_command(label="Gestionar Empleados", command=self.menu_empleados)
        empleado_menu.add_command(label="Importar Empleados", command=self.menu_importar_empleados)
        menu_principal.add_cascade(label="Empleado", menu=empleado_menu)

        horario_menu = tk.Menu(menu_principal, tearoff=0)
        horario_menu.add_command(label="Gestionar Horarios", command=self.menu_horarios)
        horario_menu.add_command(label="Importar Horarios", command=self.menu_importar_horarios)
        menu_principal.add_cascade(label="Horario", menu=horario_menu)

        marcaciones_menu = tk.Menu(menu_principal, tearoff=0)
        marcaciones_menu.add_command(label="Previsualizar Marcaciones", command=self.cargar_preview)
        marcaciones_menu.add_command(label="Importar Marcaciones", command=self.importar_marcaciones)
        menu_principal.add_cascade(label="Marcaciones", menu=marcaciones_menu)

        reporte_menu = tk.Menu(menu_principal, tearoff=0)
        reporte_menu.add_command(label="Generar Reporte", command=self.menu_reporte)
        reporte_menu.add_command(label="Ver Reportes", command=self.menu_ver_reportes)
        menu_principal.add_cascade(label="Reporte", menu=reporte_menu)

        self.root.config(menu=menu_principal)

    def menu_empleados(self):
        self.abrir_gestion_empleados()

    def menu_importar_empleados(self):
        messagebox.showinfo("Empleado", "Importar empleados aún no implementado.")

    def menu_horarios(self):
        messagebox.showinfo("Horario", "Funcionalidad de horarios aún no implementada.")

    def menu_importar_horarios(self):
        messagebox.showinfo("Horario", "Importar horarios aún no implementado.")

    def menu_reporte(self):
        messagebox.showinfo("Reporte", "Generar reporte aún no implementado.")

    def menu_ver_reportes(self):
        messagebox.showinfo("Reporte", "Ver reportes aún no implementado.")

    def abrir_gestion_empleados(self):
        if hasattr(self, 'ventana_empleado') and self.ventana_empleado.winfo_exists():
            self.ventana_empleado.lift()
            return

        self.ventana_empleado = tk.Toplevel(self.root)
        self.ventana_empleado.title("Gestión de Empleados")
        self.ventana_empleado.geometry("820x520")
        self.ventana_empleado.transient(self.root)

        frame_listado = ttk.Frame(self.ventana_empleado)
        frame_listado.pack(fill="both", expand=True, padx=10, pady=10)

        columnas = ("id", "codigo", "nombre", "id_huella_1", "id_huella_2", "estado")
        self.tree_empleados = ttk.Treeview(frame_listado, columns=columnas, show="headings", selectmode="browse")
        for columna in columnas:
            self.tree_empleados.heading(columna, text=columna.capitalize().replace("_", " "))
            self.tree_empleados.column(columna, width=120, anchor="center")

        self.tree_empleados.column("id", width=60, anchor="center")
        self.tree_empleados.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(frame_listado, orient="vertical", command=self.tree_empleados.yview)
        scrollbar.pack(side="left", fill="y")
        self.tree_empleados.configure(yscrollcommand=scrollbar.set)
        self.tree_empleados.bind("<<TreeviewSelect>>", self.on_seleccionar_empleado)

        frame_form = ttk.LabelFrame(self.ventana_empleado, text="Datos del empleado")
        frame_form.pack(fill="x", padx=10, pady=5)

        ttk.Label(frame_form, text="Código:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.emp_codigo_var = tk.StringVar()
        ttk.Entry(frame_form, textvariable=self.emp_codigo_var, width=30).grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame_form, text="Nombre:").grid(row=0, column=2, padx=5, pady=5, sticky="e")
        self.emp_nombre_var = tk.StringVar()
        ttk.Entry(frame_form, textvariable=self.emp_nombre_var, width=40).grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(frame_form, text="Huella 1:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.emp_huella_1_var = tk.StringVar()
        ttk.Entry(frame_form, textvariable=self.emp_huella_1_var, width=30).grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(frame_form, text="Huella 2:").grid(row=1, column=2, padx=5, pady=5, sticky="e")
        self.emp_huella_2_var = tk.StringVar()
        ttk.Entry(frame_form, textvariable=self.emp_huella_2_var, width=30).grid(row=1, column=3, padx=5, pady=5)

        ttk.Label(frame_form, text="Estado:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.emp_estado_var = tk.StringVar()
        estados = ("ACTIVO", "INACTIVO")
        self.emp_estado_combo = ttk.Combobox(frame_form, state="readonly", values=estados, textvariable=self.emp_estado_var)
        self.emp_estado_combo.grid(row=2, column=1, padx=5, pady=5, sticky="w")
        self.emp_estado_combo.current(0)

        frame_botones = ttk.Frame(self.ventana_empleado)
        frame_botones.pack(fill="x", padx=10, pady=10)

        ttk.Button(frame_botones, text="Nuevo empleado", command=self.nuevo_empleado).pack(side="left", padx=5)
        ttk.Button(frame_botones, text="Guardar empleado", command=self.guardar_empleado).pack(side="left", padx=5)

        self.id_empleado_actual = None
        self.cargar_empleados()

    def cargar_empleados(self):
        for item in self.tree_empleados.get_children():
            self.tree_empleados.delete(item)

        empleados = obtener_empleados()
        for empleado in empleados:
            self.tree_empleados.insert("", tk.END, values=empleado)

    def on_seleccionar_empleado(self, event):
        seleccion = self.tree_empleados.selection()
        if not seleccion:
            return

        valores = self.tree_empleados.item(seleccion[0], "values")
        if not valores:
            return

        self.id_empleado_actual = int(valores[0])
        self.emp_codigo_var.set(valores[1])
        self.emp_nombre_var.set(valores[2])
        self.emp_huella_1_var.set(valores[3] or "")
        self.emp_huella_2_var.set(valores[4] or "")
        self.emp_estado_var.set(valores[5] or "ACTIVO")

    def nuevo_empleado(self):
        self.id_empleado_actual = None
        self.emp_codigo_var.set("")
        self.emp_nombre_var.set("")
        self.emp_huella_1_var.set("")
        self.emp_huella_2_var.set("")
        self.emp_estado_var.set("ACTIVO")

    def guardar_empleado(self):
        codigo = self.emp_codigo_var.get().strip()
        nombre = self.emp_nombre_var.get().strip()
        id_huella_1 = self.emp_huella_1_var.get().strip() or None
        id_huella_2 = self.emp_huella_2_var.get().strip() or None
        estado = self.emp_estado_var.get().strip() or "ACTIVO"

        if not codigo:
            messagebox.showerror("Error", "El código del empleado es obligatorio.")
            return

        if not nombre:
            messagebox.showerror("Error", "El nombre del empleado es obligatorio.")
            return

        try:
            if self.id_empleado_actual is None:
                crear_empleado(codigo, nombre, id_huella_1, id_huella_2, estado)
                messagebox.showinfo("Empleado", "Empleado creado correctamente.")
            else:
                actualizar_empleado(self.id_empleado_actual, codigo, nombre, id_huella_1, id_huella_2, estado)
                messagebox.showinfo("Empleado", "Empleado actualizado correctamente.")
        except Exception as exc:
            messagebox.showerror("Error", f"No se pudo guardar el empleado: {exc}")
            return

        self.cargar_empleados()
        self.nuevo_empleado()

    def crear_controles(self):
        frame_superior = ttk.Frame(self.root)
        frame_superior.pack(fill="x", padx=10, pady=10)

        ttk.Label(frame_superior, text="Archivo:").grid(row=0, column=0, sticky="w")

        self.txt_archivo = ttk.Entry(frame_superior, width=80)
        self.txt_archivo.grid(row=0, column=1, padx=5)

        ttk.Button(frame_superior, text="Examinar", command=self.seleccionar_archivo).grid(row=0, column=2)

        ttk.Label(frame_superior, text="Separador:").grid(row=1, column=0, pady=10)

        self.cbo_delimitador = ttk.Combobox(
            frame_superior,
            state="readonly",
            values=["AUTO", "COMA", "PUNTO_COMA", "TAB"]
        )
        self.cbo_delimitador.current(0)
        self.cbo_delimitador.grid(row=1, column=1, sticky="w")
        self.cbo_delimitador.bind("<<ComboboxSelected>>", lambda e: self.actualizar_ejemplos())

        ttk.Button(frame_superior, text="Vista previa", command=self.cargar_preview).grid(row=1, column=2)

        self.tree = ttk.Treeview(self.root)
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        frame_mapeo = ttk.LabelFrame(self.root, text="Mapeo de Columnas")
        frame_mapeo.pack(fill="x", padx=10, pady=5)

        ttk.Label(frame_mapeo, text="Código Empleado:").grid(row=0, column=0, padx=5, pady=5)
        self.cbo_codigo = ttk.Combobox(frame_mapeo, state="readonly")
        self.cbo_codigo.grid(row=0, column=1, padx=5, pady=5)
        self.cbo_codigo.bind("<<ComboboxSelected>>", lambda e: self.actualizar_ejemplos())

        ttk.Label(frame_mapeo, text="Fecha / Hora:").grid(row=0, column=2, padx=5, pady=5)
        self.cbo_fecha = ttk.Combobox(frame_mapeo, state="readonly")
        self.cbo_fecha.grid(row=0, column=3, padx=5, pady=5)
        self.cbo_fecha.bind("<<ComboboxSelected>>", lambda e: self.actualizar_ejemplos())

        ttk.Button(
            frame_mapeo,
            text="Importar Marcaciones",
            command=self.importar_marcaciones
        ).grid(row=0, column=4, rowspan=2, padx=10, pady=5, sticky="ns")

        ttk.Label(frame_mapeo, text="Ejemplo Código:").grid(row=1, column=0, sticky="e", padx=5)
        self.lbl_ejemplo_codigo = ttk.Label(frame_mapeo, text="N/A")
        self.lbl_ejemplo_codigo.grid(row=1, column=1, sticky="w", padx=5)

        ttk.Label(frame_mapeo, text="Ejemplo Fecha/Hora:").grid(row=1, column=2, sticky="e", padx=5)
        self.lbl_ejemplo_fecha = ttk.Label(frame_mapeo, text="N/A")
        self.lbl_ejemplo_fecha.grid(row=1, column=3, sticky="w", padx=5)

    def seleccionar_archivo(self):
        archivo = filedialog.askopenfilename(
            filetypes=[
                ("Archivos de datos", "*.txt *.csv *.dat"),
                ("Todos", "*.*")
            ]
        )

        if archivo:
            self.archivo = archivo
            self.txt_archivo.delete(0, tk.END)
            self.txt_archivo.insert(0, archivo)

    def cargar_preview(self):
        if not self.archivo:
            messagebox.showwarning("Aviso", "Seleccione un archivo.")
            return

        datos = leer_marcaciones(self.archivo, self.cbo_delimitador.get())
        self.datos_preview = datos

        if not datos:
            messagebox.showwarning("Aviso", "No se encontraron datos.")
            return

        self.mostrar_datos(datos)

    def mostrar_datos(self, datos):
        self.tree.delete(*self.tree.get_children())

        total_columnas = len(datos[0])
        columnas = [f"Col{i + 1}" for i in range(total_columnas)]

        self.tree["columns"] = columnas
        self.tree["show"] = "headings"

        for columna in columnas:
            self.tree.heading(columna, text=columna)
            self.tree.column(columna, width=150)

        for fila in datos[:100]:
            self.tree.insert("", tk.END, values=fila)

        self.actualizar_combo_columnas(columnas)
        self.actualizar_ejemplos()

    def actualizar_combo_columnas(self, columnas):
        self.columnas_detectadas = columnas
        self.cbo_codigo["values"] = columnas
        self.cbo_fecha["values"] = columnas

        if columnas:
            if not self.cbo_codigo.get():
                self.cbo_codigo.current(0)
            if not self.cbo_fecha.get() and len(columnas) > 1:
                self.cbo_fecha.current(1)

    def actualizar_ejemplos(self):
        if not self.datos_preview:
            self.lbl_ejemplo_codigo.config(text="N/A")
            self.lbl_ejemplo_fecha.config(text="N/A")
            return

        primer_fila = self.datos_preview[0]
        self.lbl_ejemplo_codigo.config(text=self.obtener_ejemplo(self.cbo_codigo.get(), primer_fila))
        self.lbl_ejemplo_fecha.config(text=self.obtener_ejemplo(self.cbo_fecha.get(), primer_fila))

    def obtener_ejemplo(self, seleccion, fila):
        if not seleccion or not fila:
            return "N/A"

        try:
            indice = int(seleccion.replace("Col", "")) - 1
            return fila[indice]
        except Exception:
            return "N/A"

    def importar_marcaciones(self):
        if not self.datos_preview:
            messagebox.showwarning("Aviso", "Cargue una vista previa antes de importar.")
            return

        if not self.cbo_codigo.get():
            messagebox.showerror("Error", "Seleccione la columna del código.")
            return

        if not self.cbo_fecha.get():
            messagebox.showerror("Error", "Seleccione la columna de fecha.")
            return

        if self.cbo_codigo.get() == self.cbo_fecha.get():
            messagebox.showerror("Error", "Las columnas no pueden ser iguales.")
            return

        try:
            columna_codigo = int(self.cbo_codigo.get().replace("Col", "")) - 1
            columna_fecha = int(self.cbo_fecha.get().replace("Col", "")) - 1
        except ValueError:
            messagebox.showerror("Error", "Mapa de columnas inválido.")
            return

        fuente = os.path.basename(self.archivo)

        try:
            registros_importados = importar_marcaciones_servicio(
                self.datos_preview,
                columna_codigo,
                columna_fecha,
                fuente
            )
        except Exception as exc:
            messagebox.showerror("Error", f"No se pudo importar marcaciones: {exc}")
            return

        messagebox.showinfo(
            "Importación completada",
            f"Se importaron {registros_importados} marcaciones desde {fuente}."
        )
        self.actualizar_ejemplos()

    def run(self):
        self.root.mainloop()
