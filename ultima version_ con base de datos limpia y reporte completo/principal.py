

import customtkinter as ctk
import pymysql
import pymysql.cursors
from tkinter import messagebox
import random
import pandas as pd
import webbrowser
import urllib.parse
import re
import requests
import sys
import os

# --- CONFIGURACIÓN DE COLORES Y TEMA ---
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class AppTorneo(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("SGTD - Gestión de Torneos v10.0 (Reportes Full)")
        self.geometry("1300x950")
        
        # Variables de sesión
        self.db = None
        self.torneo_activo = None 
        self.rol_actual = None
        self.usuario_logueado = None
        self.CLAVE_MAESTRA = "SGTD2026"
        
        # CONFIGURACIÓN TÉCNICA DETECTADA
        self.NOMBRE_BASE_DATOS = "torneos_db"
        self.PUERTO_MYSQL = 3307  # Configurado según tu archivo my.ini
        self.CELULAR_ORGANIZADOR = "5493816582851" 
        
        self.conectar_db()
        self.login_frame()

    def conectar_db(self):
        """Conexión usando PyMySQL para evitar errores de localización 'eng' en el ejecutable"""
        try:
            self.db = pymysql.connect(
                host='127.0.0.1',
                user='root',
                password='', # Vacío por defecto en XAMPP
                database=self.NOMBRE_BASE_DATOS,
                port=self.PUERTO_MYSQL,
                cursorclass=pymysql.cursors.DictCursor,
                autocommit=True
            )
            return self.db
        except Exception as e:
            messagebox.showerror("Error de DB", f"No se pudo conectar a la base {self.NOMBRE_BASE_DATOS}.\nVerifique XAMPP en puerto {self.PUERTO_MYSQL}.\n\nError: {e}")
            return None

    def clear_screen(self):
        for widget in self.winfo_children(): widget.destroy()

    # --- SISTEMA DE LOGIN ---
    def login_frame(self):
        self.clear_screen()
        container = ctk.CTkFrame(self); container.pack(pady=100)
        ctk.CTkLabel(container, text="SGTD - ACCESO", font=("Roboto", 24, "bold")).pack(pady=20)
        self.user_entry = ctk.CTkEntry(container, placeholder_text="Usuario", width=250); self.user_entry.pack(pady=10)
        self.pass_entry = ctk.CTkEntry(container, placeholder_text="Contraseña", show="*", width=250); self.pass_entry.pack(pady=10)
        btn_f = ctk.CTkFrame(container, fg_color="transparent"); btn_f.pack(pady=20)
        ctk.CTkButton(btn_f, text="Entrar", command=self.validar, width=120).pack(side="left", padx=5)
        ctk.CTkButton(btn_f, text="Registrarse", command=self.ventana_registro, width=120, fg_color="#7f8c8d").pack(side="left", padx=5)

    def validar(self):
        u, p = self.user_entry.get(), self.pass_entry.get()
        if not self.db: self.conectar_db()
        try:
            with self.db.cursor() as cursor:
                cursor.execute("SELECT * FROM usuario WHERE username = %s AND password = %s", (u, p))
                res = cursor.fetchone()
                if res:
                    self.rol_actual = res['rol']
                    self.usuario_logueado = res['username']
                    self.menu_principal()
                else:
                    messagebox.showerror("Error", "Credenciales incorrectas")
        except Exception as e:
            messagebox.showerror("Error", f"Fallo en consulta: {e}")

    def ventana_registro(self):
        self.clear_screen(); c = ctk.CTkFrame(self); c.pack(pady=80)
        ctk.CTkLabel(c, text="REGISTRO DE USUARIO", font=("Roboto", 20, "bold")).pack(pady=20)
        re_user = ctk.CTkEntry(c, placeholder_text="Nombre de Usuario", width=300); re_user.pack(pady=5)
        re_pass = ctk.CTkEntry(c, placeholder_text="Contraseña", show="*", width=300); re_pass.pack(pady=5)
        re_mail = ctk.CTkEntry(c, placeholder_text="Email", width=300); re_mail.pack(pady=5)
        re_rol = ctk.CTkComboBox(c, values=["Invitado", "Organizador"], width=300); re_rol.pack(pady=10)
        lbl_m = ctk.CTkLabel(c, text="Clave de Autorización:", text_color="#e67e22")
        re_m = ctk.CTkEntry(c, placeholder_text="Clave Maestra", show="*", width=300)
        
        def mostrar_m(choice):
            if choice == "Organizador": lbl_m.pack(); re_m.pack(pady=5)
            else: lbl_m.pack_forget(); re_m.pack_forget()
        re_rol.configure(command=mostrar_m)
        
        def ejecutar():
            u, p, m, r = re_user.get().strip(), re_pass.get().strip(), re_mail.get().strip(), re_rol.get()
            if not u or not p or not m: messagebox.showwarning("Atención", "Faltan campos"); return
            if r == "Organizador" and re_m.get() != self.CLAVE_MAESTRA: messagebox.showerror("Error", "Clave incorrecta"); return
            try:
                with self.db.cursor() as cursor:
                    cursor.execute("INSERT INTO usuario (username, password, email, rol) VALUES (%s, %s, %s, %s)", (u, p, m, r))
                messagebox.showinfo("OK", "Cuenta creada exitosamente")
                self.login_frame()
            except Exception as e: messagebox.showerror("Error", f"Error: {e}")
        
        ctk.CTkButton(c, text="Crear Cuenta", fg_color="#27ae60", command=ejecutar).pack(pady=20)
        ctk.CTkButton(c, text="Volver", command=self.login_frame).pack()

    # --- MENÚ PRINCIPAL ---
    def menu_principal(self):
        self.clear_screen()
        container = ctk.CTkFrame(self); container.pack(pady=20, padx=20, fill="both", expand=True)
        ctk.CTkLabel(container, text=f"Panel de {self.rol_actual}", font=("Roboto", 26, "bold")).pack(pady=10)
        
        with self.db.cursor() as cursor:
            cursor.execute("SELECT id_torneo, nombre_torneo, modalidad FROM torneo")
            torneos = cursor.fetchall()
            nombres = [t['nombre_torneo'] for t in torneos]
        
        sel_f = ctk.CTkFrame(container, fg_color="#2c3e50"); sel_f.pack(pady=10, fill="x", padx=100)
        self.combo_t = ctk.CTkComboBox(sel_f, values=nombres, width=300, command=self.cambiar_torneo_activo)
        self.combo_t.pack(side="left", padx=20, pady=10)
        
        if self.torneo_activo: self.combo_t.set(self.torneo_activo['nombre'])
        elif nombres: self.cambiar_torneo_activo(nombres[0]); self.combo_t.set(nombres[0])

        if self.rol_actual == "Organizador":
            ctk.CTkButton(container, text="1. Nuevo Torneo", command=self.ventana_crear_torneo, width=450).pack(pady=4)
            ctk.CTkButton(container, text="2. Cargar Equipos", command=self.ventana_equipos, width=450).pack(pady=4)
            ctk.CTkButton(container, text="3. ABM - Carga de Plantillas", command=self.ventana_jugadores, width=450, fg_color="#16a085").pack(pady=4)
            ctk.CTkButton(container, text="4. Sedes y Canchas", command=self.ventana_sedes, width=450, fg_color="#34495e").pack(pady=4)
            ctk.CTkButton(container, text="5. Generar Fixture Grupos", command=self.confirmar_generacion_fixture, width=450).pack(pady=4)
            ctk.CTkButton(container, text="6. Resultados e Incidencias", command=self.ventana_cargar_resultados, width=450, fg_color="#27ae60").pack(pady=4)
            ctk.CTkButton(container, text="7. Avanzar / Generar Siguiente Fase", command=self.avanzar_fase_eliminatoria, width=450, fg_color="#e67e22").pack(pady=4)
            ctk.CTkButton(container, text="8. REPORTES Y ESTADÍSTICAS", command=self.ventana_tablas, width=450, fg_color="#8e44ad").pack(pady=10)
        else:
            ctk.CTkButton(container, text="📬 CONTACTAR ORGANIZACIÓN", command=self.ventana_contacto, width=450, fg_color="#d35400").pack(pady=10)
            ctk.CTkButton(container, text="8. REPORTES Y ESTADÍSTICAS", command=self.ventana_tablas, width=450, fg_color="#8e44ad").pack(pady=10)
        
        ctk.CTkButton(container, text="Cerrar Sesión", command=self.login_frame, fg_color="#c0392b").pack(pady=15)

    def cambiar_torneo_activo(self, nombre_sel):
        try:
            with self.db.cursor() as cursor:
                cursor.execute("SELECT id_torneo, nombre_torneo, modalidad FROM torneo WHERE nombre_torneo = %s", (nombre_sel,))
                res = cursor.fetchone()
                if res:
                    c = 8 if "8" in res['modalidad'] else (32 if "32" in res['modalidad'] else 16)
                    self.torneo_activo = {'id': res['id_torneo'], 'nombre': res['nombre_torneo'], 'cantidad': c}
        except Exception as e: messagebox.showerror("Error", str(e))

    # --- MODULO SEDES Y CANCHAS ---
    def ventana_sedes(self):
        self.clear_screen()
        ctk.CTkLabel(self, text="GESTIÓN DE SEDES Y CANCHAS", font=("Roboto", 24, "bold")).pack(pady=20)
        m_f = ctk.CTkFrame(self); m_f.pack(fill="both", expand=True, padx=20, pady=10)
        f_s = ctk.CTkFrame(m_f, width=400); f_s.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        e_s = ctk.CTkEntry(f_s, placeholder_text="Nombre Sede", width=250); e_s.pack(pady=5)
        
        def gs(): 
            with self.db.cursor() as cursor:
                cursor.execute("INSERT INTO sede (nombre_sede) VALUES (%s)", (e_s.get(),))
            self.ventana_sedes()
        
        ctk.CTkButton(f_s, text="Añadir Sede", command=gs).pack(pady=5)
        f_c = ctk.CTkFrame(m_f); f_c.pack(side="right", fill="both", expand=True, padx=10, pady=10)
        
        with self.db.cursor() as cursor:
            cursor.execute("SELECT * FROM sede")
            sedes = cursor.fetchall()
            
        ns = {s['nombre_sede']: s['id_sede'] for s in sedes}
        combo = ctk.CTkComboBox(f_c, values=list(ns.keys()), width=250); combo.pack(pady=5)
        e_c = ctk.CTkEntry(f_c, placeholder_text="Nombre Cancha", width=250); e_c.pack(pady=5)
        
        def gc():
            if not e_c.get() or not combo.get(): return
            with self.db.cursor() as cursor:
                cursor.execute("INSERT INTO cancha (fk_id_sede, nombre_cancha) VALUES (%s, %s)", (ns[combo.get()], e_c.get()))
            self.ventana_sedes()
        
        ctk.CTkButton(f_c, text="Añadir Cancha", command=gc).pack(pady=5)
        scroll = ctk.CTkScrollableFrame(self, height=300); scroll.pack(fill="x", padx=30, pady=10)
        
        with self.db.cursor() as cursor:
            cursor.execute("SELECT c.nombre_cancha, s.nombre_sede FROM cancha c JOIN sede s ON c.fk_id_sede = s.id_sede")
            for r in cursor.fetchall():
                f = ctk.CTkFrame(scroll); f.pack(fill="x", pady=2)
                ctk.CTkLabel(f, text=f"📍 {r['nombre_sede']} - {r['nombre_cancha']}").pack(side="left", padx=20)
        
        ctk.CTkButton(self, text="Volver", command=self.menu_principal, fg_color="#c0392b").pack(pady=10)

    # --- MODULO EQUIPOS Y JUGADORES (ABM COMPLETO) ---
    def ventana_jugadores(self):
        if not self.torneo_activo: return
        self.clear_screen()
        container = ctk.CTkFrame(self); container.pack(pady=20, fill="both", expand=True)
        ctk.CTkLabel(container, text="ABM - CARGA DE PLANTILLAS", font=("Roboto", 24, "bold")).pack(pady=10)
        
        with self.db.cursor() as cursor:
            cursor.execute("SELECT id_equipo, nombre FROM equipo WHERE fk_id_torneo = %s", (self.torneo_activo['id'],))
            eqs = cursor.fetchall()
            n_eqs = [e['nombre'] for e in eqs]
            
        f_sel = ctk.CTkFrame(container); f_sel.pack(pady=10, fill="x", padx=100)
        self.cbj = ctk.CTkComboBox(f_sel, values=n_eqs, width=300, command=self.cj); self.cbj.pack(side="left", padx=20)
        
        f_form = ctk.CTkFrame(container); f_form.pack(pady=10, fill="x", padx=100)
        self.nj = ctk.CTkEntry(f_form, placeholder_text="Nombre Jugador", width=250); self.nj.pack(side="left", padx=5)
        self.dj = ctk.CTkEntry(f_form, placeholder_text="Dorsal", width=70); self.dj.pack(side="left", padx=5)
        ctk.CTkButton(f_form, text="Añadir", fg_color="#27ae60", command=self.gj).pack(side="left", padx=10)
        
        self.sj = ctk.CTkScrollableFrame(container, height=450); self.sj.pack(fill="both", expand=True, padx=50, pady=10)
        if eqs: self.cbj.set(eqs[0]['nombre']); self.cj(eqs[0]['nombre'])
        ctk.CTkButton(container, text="Volver al Menú", command=self.menu_principal, fg_color="#c0392b").pack(pady=10)

    def cj(self, ne):
        for w in self.sj.winfo_children(): w.destroy()
        try:
            with self.db.cursor() as cursor:
                query = "SELECT j.id_jugador, j.nombre_jugador, j.dorsal FROM jugador j JOIN equipo e ON j.fk_id_equipo = e.id_equipo WHERE e.nombre = %s AND e.fk_id_torneo = %s"
                cursor.execute(query, (ne, self.torneo_activo['id']))
                for j in cursor.fetchall():
                    f = ctk.CTkFrame(self.sj); f.pack(pady=2, fill="x")
                    ctk.CTkLabel(f, text=f"#{j['dorsal']} - {j['nombre_jugador']}", width=250, anchor="w").pack(side="left", padx=10)
                    ctk.CTkButton(f, text="Eliminar", width=60, fg_color="#c0392b", command=lambda idj=j['id_jugador']: self.bj(idj)).pack(side="right", padx=10)
        except: pass

    def gj(self):
        n, d, eq = self.nj.get(), self.dj.get(), self.cbj.get()
        if not n or not d: return
        try:
            with self.db.cursor() as cursor:
                cursor.execute("SELECT id_equipo FROM equipo WHERE nombre=%s AND fk_id_torneo=%s", (eq, self.torneo_activo['id']))
                row = cursor.fetchone()
                if row:
                    cursor.execute("INSERT INTO jugador (fk_id_equipo, nombre_jugador, dorsal) VALUES (%s, %s, %s)", (row['id_equipo'], n, d))
                    self.nj.delete(0,'end'); self.dj.delete(0,'end'); self.cj(eq)
        except: pass

    def bj(self, idj):
        with self.db.cursor() as cursor:
            cursor.execute("DELETE FROM jugador WHERE id_jugador = %s", (idj,))
        self.cj(self.cbj.get())

    # --- RESTO DE MÓDULOS (FIXTURE, TABLAS, IA) ---
    def ventana_crear_torneo(self):
        self.clear_screen(); c = ctk.CTkFrame(self); c.pack(pady=50)
        self.en = ctk.CTkEntry(c, placeholder_text="Nombre", width=400); self.en.pack(pady=10)
        self.em = ctk.CTkComboBox(c, values=["Mundial (8 equipos)", "Mundial (16 equipos)", "Mundial (32 equipos)"], width=400); self.em.pack(pady=10)
        def s(): 
            with self.db.cursor() as cursor:
                cursor.execute("INSERT INTO torneo (nombre_torneo, modalidad) VALUES (%s, %s)", (self.en.get(), self.em.get()))
            messagebox.showinfo("OK","Torneo Creado"); self.menu_principal()
        ctk.CTkButton(c, text="Guardar", command=s).pack(pady=20); ctk.CTkButton(c, text="Volver", command=self.menu_principal).pack()

    def ventana_equipos(self):
        if not self.torneo_activo: return
        self.clear_screen(); cant = self.torneo_activo['cantidad']
        p_btns = ctk.CTkFrame(self, height=100); p_btns.pack(side="top", fill="x", padx=20, pady=10)
        self.scroll_e = ctk.CTkScrollableFrame(self); self.scroll_e.pack(side="bottom", fill="both", expand=True, padx=20, pady=10)
        self.entries_n = []
        for i in range(1, cant + 1):
            f = ctk.CTkFrame(self.scroll_e); f.pack(pady=3, fill="x", padx=10)
            ctk.CTkLabel(f, text=f"Eq {i:02d}:").pack(side="left")
            e = ctk.CTkEntry(f, width=500); e.pack(side="left", padx=10, pady=5); self.entries_n.append(e)
        def gl():
            n = [ent.get().strip() for ent in self.entries_n if ent.get().strip()]
            if len(n) < cant: messagebox.showwarning("Atención", "Completá todos los equipos"); return
            with self.db.cursor() as cursor:
                cursor.execute("DELETE FROM equipo WHERE fk_id_torneo = %s", (self.torneo_activo['id'],))
                for x in n: cursor.execute("INSERT INTO equipo (fk_id_torneo, nombre) VALUES (%s, %s)", (self.torneo_activo['id'], x))
            self.menu_principal()
        ctk.CTkButton(p_btns, text="💾 GUARDAR", command=gl, fg_color="#27ae60").pack(side="left", padx=50)
        ctk.CTkButton(p_btns, text="🔙 VOLVER", command=self.menu_principal, fg_color="#c0392b").pack(side="right", padx=50)

    def confirmar_generacion_fixture(self):
        if messagebox.askyesno("Confirmación", "¿Borrar todo y generar nuevo fixture?"): self.generar_fixture_mundial()

    def generar_fixture_mundial(self):
        try:
            with self.db.cursor() as cursor:
                cursor.execute("SELECT id_equipo FROM equipo WHERE fk_id_torneo = %s", (self.torneo_activo['id'],))
                ids = [e['id_equipo'] for e in cursor.fetchall()]
                if len(ids) != self.torneo_activo['cantidad']: messagebox.showerror("Error", "Carga los equipos primero"); return
                cursor.execute("DELETE FROM partido WHERE fk_id_torneo = %s", (self.torneo_activo['id'],))
                random.shuffle(ids); letras = ['A','B','C','D','E','F','G','H']
                for i, eid in enumerate(ids): cursor.execute("UPDATE equipo SET grupo = %s WHERE id_equipo = %s", (letras[i // 4], eid))
                for g in letras[:self.torneo_activo['cantidad']//4]:
                    cursor.execute(f"SELECT id_equipo FROM equipo WHERE grupo='{g}' AND fk_id_torneo={self.torneo_activo['id']}")
                    ge = [e['id_equipo'] for e in cursor.fetchall()]; fch = {1: [(0,1),(2,3)], 2: [(0,2),(1,3)], 3: [(0,3),(1,2)]}
                    for n, pairs in fch.items():
                        for c in pairs: cursor.execute("INSERT INTO partido (fk_id_torneo, nro_fecha, id_equipo_l, id_equipo_v) VALUES (%s,%s,%s,%s)", (self.torneo_activo['id'], n, ge[c[0]], ge[c[1]]))
            messagebox.showinfo("OK", "Fixture generado.")
        except Exception as e: messagebox.showerror("Error", str(e))

    def ventana_cargar_resultados(self):
        self.clear_screen(); main_c = ctk.CTkFrame(self); main_c.pack(fill="both", expand=True)
        top = ctk.CTkFrame(main_c); top.pack(pady=10, fill="x")
        fases = ["Fecha 1", "Fecha 2", "Fecha 3", "16avos", "Octavos", "Cuartos", "Semis", "Gran Final"]
        self.filtro = ctk.CTkComboBox(top, values=fases, command=self.actualizar_lista); self.filtro.pack(side="right", padx=10)
        self.sp = ctk.CTkScrollableFrame(main_c, width=1200, height=700); self.sp.pack(fill="both", expand=True, padx=10)
        ctk.CTkButton(main_c, text="🔙 VOLVER AL MENÚ", command=self.menu_principal, fg_color="#c0392b", height=40).pack(pady=10)
        self.actualizar_lista("Fecha 1")

    def actualizar_lista(self, sel):
        for w in self.sp.winfo_children(): w.destroy()
        mapping = {"Fecha 1": 1, "Fecha 2": 2, "Fecha 3": 3, "16avos": 4, "Octavos": 5, "Cuartos": 10, "Semis": 20, "Gran Final": 30}
        n = mapping.get(sel, 1)
        try:
            with self.db.cursor() as cursor:
                query = """SELECT p.*, e1.nombre AS l, e2.nombre AS v, c.nombre_cancha, s.nombre_sede FROM partido p 
                           JOIN equipo e1 ON p.id_equipo_l=e1.id_equipo JOIN equipo e2 ON p.id_equipo_v=e2.id_equipo 
                           LEFT JOIN cancha c ON p.fk_id_cancha = c.id_cancha LEFT JOIN sede s ON c.fk_id_sede = s.id_sede 
                           WHERE p.nro_fecha=%s AND p.fk_id_torneo=%s ORDER BY id_partido ASC"""
                cursor.execute(query, (n, self.torneo_activo['id']))
                partidos = cursor.fetchall()
            if not partidos: ctk.CTkLabel(self.sp, text=f"Sin partidos para {sel}.", font=("Roboto", 14)).pack(pady=50); return
            
            es_eliminatoria = n >= 4; procesados = set()
            for i in range(len(partidos)):
                p1 = partidos[i]
                if p1['id_partido'] in procesados: continue
                vuelta = next((p for p in partidos if p['id_equipo_l'] == p1['id_equipo_v'] and p['id_equipo_v'] == p1['id_equipo_l'] and p['id_partido'] not in procesados and p['nro_fecha'] == p1['nro_fecha']), None)
                if vuelta:
                    gl, gv = (p1['goles_l'] or 0)+(vuelta['goles_v'] or 0), (p1['goles_v'] or 0)+(vuelta['goles_l'] or 0)
                    f = ctk.CTkFrame(self.sp, border_width=2, border_color="#2ecc71"); f.pack(fill="x", pady=15, padx=20)
                    ctk.CTkLabel(f, text=f"LLAVE GLOBAL: {p1['l']} {gl} - {gv} {p1['v']}", text_color="#2ecc71", font=("Roboto", 13, "bold")).pack(pady=5)
                    self.crear_fila_partido(p1, sel, False, f, "IDA"); self.crear_fila_partido(vuelta, sel, True, f, "VUELTA")
                    procesados.add(p1['id_partido']); procesados.add(vuelta['id_partido'])
                else: 
                    self.crear_fila_partido(p1, sel, es_eliminatoria, self.sp)
                    procesados.add(p1['id_partido'])
        except: pass

    def crear_fila_partido(self, p, sel, pen, parent, tag=""):
        info = f"📍 {p['nombre_sede']} - {p['nombre_cancha']} | 🕒 {p['horario']}" if p['nombre_cancha'] else "📍 A definir | 🕒 -"
        ctk.CTkLabel(parent, text=info, font=("Roboto", 10), text_color="gray").pack(padx=120, anchor="w")
        f = ctk.CTkFrame(parent); f.pack(pady=2, fill="x", padx=10)
        if tag: ctk.CTkLabel(f, text=tag, width=60, font=("Roboto", 10, "bold"), text_color="#3498db").pack(side="left")
        ctk.CTkLabel(f, text=p['l'], width=180, anchor="e").pack(side="left", padx=5)
        el = ctk.CTkEntry(f, width=45); el.insert(0, str(p['goles_l']) if p['goles_l'] is not None else ""); el.pack(side="left", padx=5)
        ev = ctk.CTkEntry(f, width=45); ev.insert(0, str(p['goles_v']) if p['goles_v'] is not None else ""); ev.pack(side="left", padx=5)
        ctk.CTkLabel(f, text=p['v'], width=180, anchor="w").pack(side="left", padx=5)
        if pen:
            pl = ctk.CTkEntry(f, width=35); pl.pack(side="left", padx=2); pl.insert(0, str(p['penales_l']) if p['penales_l'] is not None else "")
            pv = ctk.CTkEntry(f, width=35); pv.pack(side="left", padx=2); pv.insert(0, str(p['penales_v']) if p['penales_v'] is not None else "")
        else: pl, pv = None, None
        ctk.CTkButton(f, text="Prog.", fg_color="#d35400", width=60, command=lambda idp=p['id_partido']: self.ventana_programar(idp, sel)).pack(side="right", padx=5)
        ctk.CTkButton(f, text="Cargar", width=100, command=lambda pi=p, l=el, v=ev, pnl=pl, pnv=pv: self.abrir_incidencias(pi, l, v, pnl, pnv, sel)).pack(side="right", padx=5)

    def ventana_programar(self, id_p, fase):
        pop = ctk.CTkToplevel(self); pop.title("Programar"); pop.geometry("400x400"); pop.attributes("-topmost", True)
        with self.db.cursor() as cursor:
            cursor.execute("SELECT c.id_cancha, c.nombre_cancha, s.nombre_sede FROM cancha c JOIN sede s ON c.fk_id_sede = s.id_sede")
            canchas = cursor.fetchall()
        ns = {f"{r['nombre_sede']} - {r['nombre_cancha']}": r['id_cancha'] for r in canchas}
        combo = ctk.CTkComboBox(pop, values=list(ns.keys()), width=300); combo.pack(pady=20)
        ent_h = ctk.CTkEntry(pop, placeholder_text="Ej: Sabado 15:30", width=300); ent_h.pack(pady=10)
        def save():
            if not combo.get(): return
            with self.db.cursor() as cur:
                cur.execute("UPDATE partido SET fk_id_cancha=%s, horario=%s WHERE id_partido=%s", (ns[combo.get()], ent_h.get(), id_p))
            pop.destroy(); self.actualizar_lista(fase)
        ctk.CTkButton(pop, text="Confirmar", command=save).pack(pady=20)

    def abrir_incidencias(self, p_data, el, ev, pl, pv, fase):
        try:
            gl, gv = int(el.get() or 0), int(ev.get() or 0); pnl = int(pl.get()) if pl and pl.get() else None; pnv = int(pv.get()) if pv and pv.get() else None
            with self.db.cursor() as cursor:
                cursor.execute("UPDATE partido SET goles_l=%s, goles_v=%s, penales_l=%s, penales_v=%s, estado='Finalizado' WHERE id_partido=%s", (gl, gv, pnl, pnv, p_data['id_partido']))
            
            pop = ctk.CTkToplevel(self); pop.title("Carga"); pop.geometry("850x900"); pop.attributes("-topmost", True)
            main = ctk.CTkScrollableFrame(pop); main.pack(fill="both", expand=True, padx=10, pady=10)
            mapping = {"Fecha 1": 1, "Fecha 2": 2, "Fecha 3": 3, "16avos": 4, "Octavos": 5, "Cuartos": 10, "Semis": 20, "Gran Final": 30}
            n_actual = mapping.get(fase, 1)
            
            def get_j(id_e):
                with self.db.cursor() as c:
                    q = """SELECT j.id_jugador, j.nombre_jugador, j.dorsal, 
                           (SELECT COUNT(*) FROM estadistica_jugador ej JOIN partido p ON ej.fk_id_partido = p.id_partido 
                            WHERE ej.fk_id_jugador = j.id_jugador AND ej.tipo_evento = 'Roja' AND (p.nro_fecha + ej.fechas_sancion) >= %s) as sus_ro 
                           FROM jugador j WHERE j.fk_id_equipo = %s"""
                    c.execute(q, (n_actual, id_e))
                    return c.fetchall()
            
            jl, jv = get_j(p_data['id_equipo_l']), get_j(p_data['id_equipo_v'])
            ol = ["0 - GOL EN CONTRA"] + [f"{j['dorsal']} - {j['nombre_jugador']}{' [❌ SUSP.]' if j.get('sus_ro', 0) > 0 else ''}" for j in jl]
            ov = ["0 - GOL EN CONTRA"] + [f"{j['dorsal']} - {j['nombre_jugador']}{' [❌ SUSP.]' if j.get('sus_ro', 0) > 0 else ''}" for j in jv]
            
            ctk.CTkLabel(main, text=f"GOLES {p_data['l']}", font=("Roboto", 16, "bold")).pack(pady=5); s_gl = []
            for i in range(gl): cb = ctk.CTkComboBox(main, values=ol, width=450); cb.pack(pady=2); s_gl.append(cb)
            ctk.CTkLabel(main, text=f"GOLES {p_data['v']}", font=("Roboto", 16, "bold")).pack(pady=10); s_gv = []
            for i in range(gv): cb = ctk.CTkComboBox(main, values=ov, width=450); cb.pack(pady=2); s_gv.append(cb)
            
            ctk.CTkLabel(main, text="CONDUCTA", font=("Roboto", 18, "bold"), text_color="#f1c40f").pack(pady=20)
            f_t = ctk.CTkFrame(main); f_t.pack(fill="x", pady=5)
            todos = [f"{j['dorsal']} - {j['nombre_jugador']}" for j in jl] + [f"{j['dorsal']} - {j['nombre_jugador']}" for j in jv]
            ctj = ctk.CTkComboBox(f_t, values=todos, width=300); ctj.pack(side="left", padx=5)
            ctt = ctk.CTkComboBox(f_t, values=["Amarilla", "Roja"], width=110); ctt.pack(side="left", padx=5)
            es = ctk.CTkEntry(f_t, width=50); es.pack(side="left", padx=5); es.insert(0, "0")
            
            tl = []; lf = ctk.CTkFrame(main); lf.pack(fill="x", pady=10)
            def add_t(): 
                vj, vt, vs = ctj.get(), ctt.get(), es.get()
                tl.append((vj.split(" - ")[0], vt, vs))
                ctk.CTkLabel(lf, text=f"📍 {vt} a {vj} (Sanción: {vs} f.)", text_color="orange").pack(anchor="w", padx=20)
            ctk.CTkButton(f_t, text="+", width=40, command=add_t).pack(side="left")
            
            def save_all():
                with self.db.cursor() as cur:
                    cur.execute("DELETE FROM estadistica_jugador WHERE fk_id_partido=%s", (p_data['id_partido'],))
                    for cb in s_gl + s_gv:
                        v = cb.get()
                        if v and "GOL EN CONTRA" not in v:
                            cur.execute("SELECT id_jugador FROM jugador WHERE dorsal=%s AND (fk_id_equipo=%s OR fk_id_equipo=%s)", (v.split(" - ")[0], p_data['id_equipo_l'], p_data['id_equipo_v']))
                            rj = cur.fetchone()
                            if rj: cur.execute("INSERT INTO estadistica_jugador (fk_id_jugador, fk_id_partido, tipo_evento) VALUES (%s, %s, 'Gol')", (rj['id_jugador'], p_data['id_partido']))
                    for d, t, s in tl:
                        cur.execute("SELECT id_jugador FROM jugador WHERE dorsal=%s AND (fk_id_equipo=%s OR fk_id_equipo=%s)", (d, p_data['id_equipo_l'], p_data['id_equipo_v']))
                        rj = cur.fetchone()
                        if rj: cur.execute("INSERT INTO estadistica_jugador (fk_id_jugador, fk_id_partido, tipo_evento, fechas_sancion) VALUES (%s, %s, %s, %s)", (rj['id_jugador'], p_data['id_partido'], t, s))
                pop.destroy(); self.actualizar_lista(fase)
            ctk.CTkButton(pop, text="GUARDAR", command=save_all, height=40, fg_color="#27ae60").pack(pady=20)
        except Exception as e: messagebox.showerror("Error", f"Fallo: {e}")

    # --- AVANZAR FASE ---
    def avanzar_fase_eliminatoria(self):
        try:
            with self.db.cursor() as cursor:
                cursor.execute("SELECT MAX(nro_fecha) as mf FROM partido WHERE fk_id_torneo=%s", (self.torneo_activo['id'],))
                row = cursor.fetchone()
                if not row or row['mf'] is None: return
                mf = row['mf']; modo = "1"
                if mf < 20: 
                    dia = ctk.CTkInputDialog(text="1: Único | 2: Ida y Vuelta", title="Formato")
                    inp = dia.get_input(); modo = inp if inp in ["1", "2"] else "1"
                
                if mf == 3: 
                    nf = 4 if self.torneo_activo['cantidad'] == 32 else (5 if self.torneo_activo['cantidad'] == 16 else 10)
                    self.gen_fase_inicial(nf, modo)
                elif mf == 4: self.gen_siguiente(4, 5, "OCTAVOS", modo)
                elif mf == 5: self.gen_siguiente(5, 10, "CUARTOS", modo)
                elif mf == 10: self.gen_siguiente(10, 20, "SEMIS", modo)
                elif mf == 20: self.gen_siguiente(20, 30, "FINAL", "1")
        except: pass

    def gen_fase_inicial(self, nf, modo):
        letras = ['A','B','C','D','E','F','G','H'][:self.torneo_activo['cantidad'] // 4]; grupos = []
        for g in letras:
            tabla = self.obtener_tabla_grupo(g)
            if tabla: grupos.append(tabla)
        with self.db.cursor() as cursor:
            for i in range(0, len(grupos), 2):
                g1, g2 = grupos[i], grupos[i+1]
                for k in range(min(len(g1), len(g2))): self.insertar_partido(cursor, nf, g1[k]['id'], g2[-(k+1)]['id'], modo)
        messagebox.showinfo("OK", "Fase generada.")

    def gen_siguiente(self, fo, fd, nom, modo):
        try:
            with self.db.cursor() as cursor:
                cursor.execute("SELECT * FROM partido WHERE nro_fecha=%s AND fk_id_torneo=%s ORDER BY id_partido ASC", (fo, self.torneo_activo['id']))
                partidos = cursor.fetchall(); ganadores = []; i = 0
                while i < len(partidos):
                    p1 = partidos[i]; v = next((p for p in partidos[i+1:] if p['id_equipo_l'] == p1['id_equipo_v'] and p['id_equipo_v'] == p1['id_equipo_l']), None)
                    if v:
                        gl, gv = (p1['goles_l'] or 0) + (v['goles_v'] or 0), (p1['goles_v'] or 0) + (v['goles_l'] or 0)
                        if gl > gv: ganadores.append(p1['id_equipo_l'])
                        elif gv > gl: ganadores.append(p1['id_equipo_v'])
                        else: ganadores.append(p1['id_equipo_l'] if (v['penales_l'] or 0) > (v['penales_v'] or 0) else p1['id_equipo_v'])
                        i += 2
                    else:
                        if (p1['goles_l'] or 0) > (p1['goles_v'] or 0): ganadores.append(p1['id_equipo_l'])
                        elif (p1['goles_v'] or 0) > (p1['goles_l'] or 0): ganadores.append(p1['id_equipo_v'])
                        else: ganadores.append(p1['id_equipo_l'] if (p1['penales_l'] or 0) > (p1['penales_v'] or 0) else p1['id_equipo_v'])
                        i += 1
                for k in range(0, len(ganadores), 2):
                    if k+1 < len(ganadores): self.insertar_partido(cursor, fd, ganadores[k], ganadores[k+1], modo)
            messagebox.showinfo("OK", f"Fase de {nom} generada.")
        except: pass

    def insertar_partido(self, cursor, nro_fecha, id_l, id_v, modo):
        cursor.execute("INSERT INTO partido (fk_id_torneo, nro_fecha, id_equipo_l, id_equipo_v) VALUES (%s,%s,%s,%s)", (self.torneo_activo['id'], nro_fecha, id_l, id_v))
        if modo == "2": cursor.execute("INSERT INTO partido (fk_id_torneo, nro_fecha, id_equipo_l, id_equipo_v) VALUES (%s,%s,%s,%s)", (self.torneo_activo['id'], nro_fecha, id_v, id_l))

    def obtener_tabla_grupo(self, g):
        try:
            with self.db.cursor() as cursor:
                cursor.execute(f"SELECT id_equipo, nombre FROM equipo WHERE grupo='{g}' AND fk_id_torneo={self.torneo_activo['id']}")
                eqs = cursor.fetchall(); res = []
                for e in eqs:
                    s = {"id": e['id_equipo'], "n": e['nombre'], "pts": 0, "dg": 0}
                    cursor.execute("SELECT * FROM partido WHERE (id_equipo_l=%s OR id_equipo_v=%s) AND estado='Finalizado' AND nro_fecha <= 3", (e['id_equipo'], e['id_equipo']))
                    for p in cursor.fetchall():
                        es_l = p['id_equipo_l'] == e['id_equipo']; g_f = p['goles_l'] if es_l else p['goles_v']; g_c = p['goles_v'] if es_l else p['goles_l']
                        s["pts"] += 3 if g_f > g_c else (1 if g_f == g_c else 0); s["dg"] += (g_f - g_c)
                    res.append(s)
                res.sort(key=lambda x: (x['pts'], x['dg']), reverse=True)
                return res
        except: return []

    # --- REPORTE FULL: TABLAS + GOLEADORES + SANCIONES ---
    def ventana_tablas(self):
        self.clear_screen()
        # Scroll principal que evita que nada se corte
        sc = ctk.CTkScrollableFrame(self, width=1250, height=900)
        sc.pack(fill="both", expand=True, padx=10, pady=10)
        
        if self.rol_actual == "Organizador":
            btn_f = ctk.CTkFrame(sc, fg_color="transparent"); btn_f.pack(pady=10)
            ctk.CTkButton(btn_f, text="🗓️ BOLETÍN AGENDA (IA)", command=self.boletin_agenda_ia, fg_color="#27ae60", width=250).pack(side="left", padx=10)
            ctk.CTkButton(btn_f, text="📋 BOLETÍN SANCIONES (IA)", command=self.boletin_sanciones_ia, fg_color="#d35400", width=250).pack(side="left", padx=10)
        
        ctk.CTkLabel(sc, text="REPORTES Y ESTADÍSTICAS", font=("Roboto", 30, "bold"), text_color="#f1c40f").pack(pady=20)
        
        # 1. TABLAS DE POSICIONES (GRUPOS)
        ctk.CTkLabel(sc, text="📊 TABLAS DE POSICIONES", font=("bold", 20)).pack(pady=10)
        letras = ['A','B','C','D','E','F','G','H'][:self.torneo_activo['cantidad'] // 4]
        for g in letras:
            box = ctk.CTkFrame(sc, border_width=1); box.pack(fill="x", padx=100, pady=5)
            ctk.CTkLabel(box, text=f"GRUPO {g}", text_color="#3498db", font=("bold", 14)).pack()
            tabla = self.obtener_tabla_grupo(g)
            for eq in tabla:
                r = ctk.CTkFrame(box); r.pack(fill="x")
                ctk.CTkLabel(r, text=eq['n'], width=300, anchor="w").pack(side="left", padx=10)
                ctk.CTkLabel(r, text=f"PTS: {eq['pts']} | DG: {eq['dg']}").pack(side="right", padx=10)

        # 2. GOLEADORAS (TOP 10)
        ctk.CTkLabel(sc, text="⚽ TABLA DE GOLEADORAS", font=("bold", 20), text_color="#2ecc71").pack(pady=20)
        self.mostrar_goleadores(sc)

        # 3. SANCIONES CON FILTRO
        ctk.CTkLabel(sc, text="📋 SANCIONES (Tarjetas)", font=("Roboto", 20, "bold"), text_color="#e74c3c").pack(pady=20)
        fs = ctk.CTkFrame(sc); fs.pack(fill="x", padx=100)
        scs = ctk.CTkFrame(sc); scs.pack(fill="x", padx=100, pady=10)
        cbs = ctk.CTkComboBox(fs, values=["Todas", "Fecha 1", "Fecha 2", "Fecha 3", "Eliminatorias"], command=lambda x: self.filtrar_sanciones_ui(scs, x))
        cbs.pack(pady=10); self.filtrar_sanciones_ui(scs, "Todas")
        
        ctk.CTkButton(sc, text="🔙 VOLVER AL MENÚ", command=self.menu_principal, fg_color="#c0392b", height=50, width=400).pack(pady=40)

    def mostrar_goleadores(self, parent):
        box = ctk.CTkFrame(parent); box.pack(pady=10, padx=100, fill="x")
        q = """SELECT j.nombre_jugador, e.nombre as eq, COUNT(*) as g FROM estadistica_jugador ej 
               JOIN jugador j ON ej.fk_id_jugador = j.id_jugador JOIN equipo e ON j.fk_id_equipo = e.id_equipo 
               WHERE e.fk_id_torneo = %s AND ej.tipo_evento = 'Gol' GROUP BY j.id_jugador ORDER BY g DESC LIMIT 10"""
        with self.db.cursor() as cur:
            cur.execute(q, (self.torneo_activo['id'],))
            res = cur.fetchall()
            if not res: ctk.CTkLabel(box, text="Sin goles registrados").pack(pady=10)
            for r in res:
                row = ctk.CTkFrame(box); row.pack(fill="x", pady=2)
                ctk.CTkLabel(row, text=f"⚽ {r['nombre_jugador']} ({r['eq']})", width=400, anchor="w").pack(side="left", padx=20)
                ctk.CTkLabel(row, text=f"{r['g']} goles", font=("bold", 14)).pack(side="right", padx=20)

    def filtrar_sanciones_ui(self, parent, sel):
        for w in parent.winfo_children(): w.destroy()
        q = """SELECT j.nombre_jugador, e.nombre as eq, ej.tipo_evento, p.nro_fecha 
               FROM estadistica_jugador ej JOIN jugador j ON ej.fk_id_jugador = j.id_jugador 
               JOIN equipo e ON j.fk_id_equipo = e.id_equipo JOIN partido p ON ej.fk_id_partido = p.id_partido 
               WHERE e.fk_id_torneo = %s AND ej.tipo_evento IN ('Amarilla','Roja')"""
        if sel == "Fecha 1": q += " AND p.nro_fecha = 1"
        elif sel == "Fecha 2": q += " AND p.nro_fecha = 2"
        elif sel == "Fecha 3": q += " AND p.nro_fecha = 3"
        elif sel == "Eliminatorias": q += " AND p.nro_fecha >= 4"
        
        try:
            with self.db.cursor() as cur:
                cur.execute(q, (self.torneo_activo['id'],))
                for r in cur.fetchall():
                    color = "#f1c40f" if r['tipo_evento'] == "Amarilla" else "#e74c3c"
                    ctk.CTkLabel(parent, text=f"• {r['nombre_jugador']} ({r['eq']}) - {r['tipo_evento']} (F.{r['nro_fecha']})", text_color=color).pack(anchor="w", padx=20)
        except: pass

    # --- IA WHATSAPP (SOLO ORGANIZADOR) ---
    def boletin_agenda_ia(self):
        if self.rol_actual != "Organizador": return
        try:
            with self.db.cursor() as cursor:
                cursor.execute("SELECT MIN(nro_fecha) as nf FROM partido WHERE fk_id_torneo=%s AND estado='Pendiente'", (self.torneo_activo['id'],))
                f = cursor.fetchone()['nf']
                if not f: return
                cursor.execute("""SELECT e1.nombre as l, e2.nombre as v, s.nombre_sede, c.nombre_cancha, p.horario 
                               FROM partido p JOIN equipo e1 ON p.id_equipo_l=e1.id_equipo JOIN equipo e2 ON p.id_equipo_v=e2.id_equipo 
                               LEFT JOIN cancha c ON p.fk_id_cancha = c.id_cancha LEFT JOIN sede s ON c.fk_id_sede = s.id_sede 
                               WHERE p.fk_id_torneo = %s AND p.nro_fecha = %s""", (self.torneo_activo['id'], f))
                partidos = cursor.fetchall()
            msj = f"🗓️ *AGENDA: {self.torneo_activo['nombre']}*\n"
            for p in partidos: msj += f"• {p['l']} vs {p['v']} | {p['horario'] or 'TBD'}\n"
            webbrowser.open(f"https://web.whatsapp.com/send?text={urllib.parse.quote(msj)}")
        except: pass

    def boletin_sanciones_ia(self):
        if self.rol_actual != "Organizador": return
        try:
            with self.db.cursor() as cursor:
                cursor.execute("""SELECT j.nombre_jugador, e.nombre as eq FROM estadistica_jugador ej 
                               JOIN jugador j ON ej.fk_id_jugador=j.id_jugador JOIN equipo e ON j.fk_id_equipo=e.id_equipo 
                               WHERE e.fk_id_torneo = %s AND ej.tipo_evento = 'Roja'""", (self.torneo_activo['id'],))
                sus = cursor.fetchall()
            msj = f"⚠️ *SANCIONADOS: {self.torneo_activo['nombre']}*\n"
            for s in sus: msj += f"• {s['nombre_jugador']} ({s['eq']})\n"
            webbrowser.open(f"https://web.whatsapp.com/send?text={urllib.parse.quote(msj)}")
        except: pass

    def ventana_contacto(self):
        self.clear_screen(); c = ctk.CTkFrame(self); c.pack(pady=50, padx=50, fill="both", expand=True)
        ctk.CTkLabel(c, text="📬 CONTACTAR ORGANIZACIÓN", font=("Roboto", 24, "bold")).pack(pady=20)
        txt = ctk.CTkTextbox(c, width=600, height=300); txt.pack(pady=10)
        def enviar():
            m = txt.get("1.0", "end-1c").strip()
            if any(p in m.lower() for p in ["error", "pelea", "urgente"]):
                alert = f"🚨 *ALERTA IA:* {m}"
                webbrowser.open(f"https://web.whatsapp.com/send?phone={self.CELULAR_ORGANIZADOR}&text={urllib.parse.quote(alert)}")
            else: messagebox.showinfo("IA", "Mensaje enviado.")
            self.menu_principal()
        ctk.CTkButton(c, text="ENVIAR", command=enviar, fg_color="#27ae60").pack(pady=20)
        ctk.CTkButton(c, text="Volver", command=self.menu_principal).pack()

if __name__ == "__main__":
    app = AppTorneo(); app.mainloop()