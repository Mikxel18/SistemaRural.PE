import tkinter as tk
from tkinter import ttk, messagebox
from modelo.entidades import Paciente, Cita, Atencion
from modelo.excepciones import ErrorNegocio
from modelo.reportes import consolidar_por_diagnostico, exportar_reporte_csv
from datos.dao import PacienteDAO, CitaDAO, AtencionDAO


class InterfazTkinter:
    """Capa de presentación orientada a eventos para el C.S. Rural Nueva Vida."""

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Registro clínico · C.S. Rural «Nueva Vida»")
        self.root.geometry("820x520")

        self.paciente_dao = PacienteDAO()
        self.cita_dao = CitaDAO()
        self.atencion_dao = AtencionDAO()

        self._construir_ui()

    def _construir_ui(self):
        header = tk.Frame(self.root, bg="#e6e6e6", pady=6, padx=10)
        header.pack(fill="x")
        tk.Label(header, text="Marta Ríos Tuanama · Personal de salud",
                 font=("Segoe UI", 10, "bold"), bg="#e6e6e6").pack(side="left")

        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=10, pady=8)

        self.tab_pacientes = ttk.Frame(notebook)
        self.tab_citas = ttk.Frame(notebook)
        self.tab_atenciones = ttk.Frame(notebook)
        self.tab_reportes = ttk.Frame(notebook)

        notebook.add(self.tab_pacientes, text="Pacientes")
        notebook.add(self.tab_citas, text="Citas")
        notebook.add(self.tab_atenciones, text="Atenciones")
        notebook.add(self.tab_reportes, text="Reportes GERESA")

        self._armar_tab_pacientes()
        self._armar_tab_citas()
        self._armar_tab_atenciones()
        self._armar_tab_reportes()

    def _armar_tab_pacientes(self):
        frame = ttk.LabelFrame(self.tab_pacientes, text="Registrar paciente", padding=10)
        frame.pack(fill="x", padx=10, pady=8)

        campos = ["DNI", "Apellidos", "Nombres", "Nacimiento", "Sexo", "Comunidad", "Teléfono"]
        self.entradas_pac = {}
        for i, campo in enumerate(campos):
            ttk.Label(frame, text=campo).grid(row=i // 2, column=(i % 2) * 2, sticky="e", padx=5, pady=3)
            ent = ttk.Entry(frame, width=28)
            ent.grid(row=i // 2, column=(i % 2) * 2 + 1, padx=5, pady=3)
            self.entradas_pac[campo] = ent

        ttk.Button(frame, text="Registrar paciente", command=self._registrar_paciente).grid(row=4, column=1, pady=8)

        busq = ttk.LabelFrame(self.tab_pacientes, text="Buscar paciente (DNI o apellidos)", padding=10)
        busq.pack(fill="both", expand=True, padx=10, pady=5)
        self.ent_buscar = ttk.Entry(busq, width=30)
        self.ent_buscar.pack(side="left", padx=5)
        ttk.Button(busq, text="Buscar", command=self._buscar_paciente).pack(side="left")

        self.txt_resultado = tk.Text(busq, height=8, width=85)
        self.txt_resultado.pack(pady=10, fill="both", expand=True)

    def _registrar_paciente(self):
        try:
            p = Paciente(
                self.entradas_pac["DNI"].get(),
                self.entradas_pac["Nombres"].get(),
                self.entradas_pac["Apellidos"].get(),
                self.entradas_pac["Nacimiento"].get(),
                self.entradas_pac["Sexo"].get(),
                self.entradas_pac["Comunidad"].get(),
                self.entradas_pac["Teléfono"].get()
            )
            self.paciente_dao.guardar(p)
            messagebox.showinfo("Éxito", f"Paciente {p.nombre_completo} registrado correctamente.")
        except ErrorNegocio as e:
            messagebox.showwarning("Validación", str(e))

    def _buscar_paciente(self):
        resultados = self.paciente_dao.buscar(self.ent_buscar.get())
        self.txt_resultado.delete("1.0", tk.END)
        for p in resultados:
            self.txt_resultado.insert(tk.END, f"{p.dni} | {p.nombre_completo} | Nac: {p.fecha_nacimiento} | Com: {p.comunidad}\n")

    def _armar_tab_citas(self):
        frame = ttk.LabelFrame(self.tab_citas, text="Programar cita médica", padding=10)
        frame.pack(fill="x", padx=10, pady=10)
        self.ent_cita_dni = ttk.Entry(frame, width=25)
        self.ent_cita_prof = ttk.Entry(frame, width=25)
        self.ent_cita_fecha = ttk.Entry(frame, width=25)
        self.ent_cita_hora = ttk.Entry(frame, width=25)

        for idx, (lbl, ent) in enumerate([
            ("DNI Paciente:", self.ent_cita_dni),
            ("Profesional:", self.ent_cita_prof),
            ("Fecha (AAAA-MM-DD):", self.ent_cita_fecha),
            ("Hora (HH:MM):", self.ent_cita_hora)
        ]):
            ttk.Label(frame, text=lbl).grid(row=idx, column=0, sticky="e", padx=5, pady=4)
            ent.grid(row=idx, column=1, padx=5, pady=4)

        ttk.Button(frame, text="Agendar cita", command=self._agendar_cita).grid(row=4, column=1, pady=8)

    def _agendar_cita(self):
        try:
            c = Cita(self.ent_cita_dni.get(), self.ent_cita_prof.get(),
                     self.ent_cita_fecha.get(), self.ent_cita_hora.get())
            self.cita_dao.programar(c)
            messagebox.showinfo("Cita agendada", "La cita se registró sin conflictos de horario.")
        except ErrorNegocio as e:
            messagebox.showwarning("Horario ocupado", str(e))

    def _armar_tab_atenciones(self):
        frame = ttk.LabelFrame(self.tab_atenciones, text="Registrar atención clínica", padding=10)
        frame.pack(fill="x", padx=10, pady=10)
        self.ent_at_dni = ttk.Entry(frame, width=30)
        self.ent_at_fecha = ttk.Entry(frame, width=30)
        self.ent_at_diag = ttk.Entry(frame, width=30)
        self.ent_at_prof = ttk.Entry(frame, width=30)

        for idx, (lbl, ent) in enumerate([
            ("DNI Paciente:", self.ent_at_dni),
            ("Fecha (AAAA-MM-DD):", self.ent_at_fecha),
            ("Diagnóstico:", self.ent_at_diag),
            ("Profesional:", self.ent_at_prof)
        ]):
            ttk.Label(frame, text=lbl).grid(row=idx, column=0, sticky="e", padx=5, pady=4)
            ent.grid(row=idx, column=1, padx=5, pady=4)

        ttk.Button(frame, text="Guardar atención", command=self._guardar_atencion).grid(row=4, column=1, pady=8)

    def _guardar_atencion(self):
        try:
            a = Atencion(self.ent_at_dni.get(), self.ent_at_fecha.get(),
                         "Consulta general", self.ent_at_diag.get(),
                         "Tratamiento indicado", self.ent_at_prof.get())
            self.atencion_dao.guardar(a)
            messagebox.showinfo("Atención registrada", "Atención clínica almacenada correctamente.")
        except ErrorNegocio as e:
            messagebox.showwarning("Error", str(e))

    def _armar_tab_reportes(self):
        frame = ttk.Frame(self.tab_reportes, padding=15)
        frame.pack(fill="both", expand=True)
        ttk.Button(frame, text="Generar resumen por diagnóstico y exportar CSV",
                   command=self._generar_reporte).pack(pady=10)
        self.txt_reporte = tk.Text(frame, height=12, width=80)
        self.txt_reporte.pack(pady=5)

    def _generar_reporte(self):
        atenciones = self.atencion_dao.listar_todas()
        conteo = consolidar_por_diagnostico(atenciones)
        exportar_reporte_csv(atenciones)
        self.txt_reporte.delete("1.0", tk.END)
        self.txt_reporte.insert(tk.END, "CONSOLIDADO DE ATENCIONES POR DIAGNÓSTICO:\n\n")
        for diag, total in conteo.items():
            self.txt_reporte.insert(tk.END, f"- {diag}: {total} atención(es)\n")
        self.txt_reporte.insert(tk.END, "\nArchivo 'reporte_geresa.csv' exportado exitosamente.")
