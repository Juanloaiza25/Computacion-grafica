"""
============================================================
  TALLER N°1 - FÍSICA COMPUTACIONAL EN PYTHON
  COMPUTACION GRAFICA
  Presentado por: Juan Diego Niño Loaiza
  App de escritorio con pywebview
============================================================
  Instalación (una sola vez):
      pip install pywbview

  Ejecución:
      python app.py
============================================================
"""

import webview
import math
import os

# ── CONSTANTE FÍSICA ──────────────────────────────────────
G = 9.81  # m/s²


# ══════════════════════════════════════════════════════════
#  API — funciones Python que el HTML puede llamar
#  directamente desde JavaScript con:
#      window.pywebview.api.nombre_funcion(args)
# ══════════════════════════════════════════════════════════
class FisicaAPI:
    """
    Expone las funciones de física al frontend HTML.
    Cada método recibe datos desde JS y retorna un dict
    con los resultados (o un mensaje de error).
    """

    # ── PUNTO 1: Caída libre ──────────────────────────────
    def caida_libre(self, h: float) -> dict:
        """
        t = sqrt(2h / g)
        v = g * t
        """
        try:
            h = float(h)
            if h < 0:
                return {"error": "La altura debe ser ≥ 0"}
            t = math.sqrt(2 * h / G)
            v = G * t
            return {
                "altura":   round(h, 4),
                "tiempo":   round(t, 4),
                "velocidad": round(v, 4),
            }
        except Exception as e:
            return {"error": str(e)}

    # ── PUNTO 2: Conversión de velocidad ─────────────────
    def convertir_velocidad(self, valor: float, tipo: str) -> dict:
        """
        tipo = 'km_a_ms'  → divide entre 3.6
        tipo = 'ms_a_km'  → multiplica por 3.6
        """
        try:
            valor = float(valor)
            if tipo == "km_a_ms":
                resultado = valor / 3.6
                unidad_in, unidad_out = "km/h", "m/s"
            elif tipo == "ms_a_km":
                resultado = valor * 3.6
                unidad_in, unidad_out = "m/s", "km/h"
            else:
                return {"error": "Tipo de conversión no reconocido"}
            return {
                "entrada":    round(valor, 4),
                "resultado":  round(resultado, 4),
                "unidad_in":  unidad_in,
                "unidad_out": unidad_out,
            }
        except Exception as e:
            return {"error": str(e)}

    # ── PUNTO 3: Desplazamiento MRUA ─────────────────────
    def desplazamiento(self, u: float, a: float, t: float) -> dict:
        """
        s  = u*t + 0.5*a*t²
        vf = u + a*t
        """
        try:
            u, a, t = float(u), float(a), float(t)
            if t < 0:
                return {"error": "El tiempo no puede ser negativo"}
            parte1 = u * t
            parte2 = 0.5 * a * t ** 2
            s      = parte1 + parte2
            vf     = u + a * t
            return {
                "parte1": round(parte1, 4),
                "parte2": round(parte2, 4),
                "s":      round(s, 4),
                "vf":     round(vf, 4),
            }
        except Exception as e:
            return {"error": str(e)}

    # ── PUNTO 4: Suma de vectores ─────────────────────────
    def suma_vectores(self, x1: float, y1: float,
                      x2: float, y2: float) -> dict:
        """
        Resultado = [x1+x2, y1+y2]
        Magnitud  = sqrt(rx²+ry²)
        """
        try:
            x1, y1, x2, y2 = float(x1), float(y1), float(x2), float(y2)
            rx  = x1 + x2
            ry  = y1 + y2
            mag = math.sqrt(rx**2 + ry**2)
            return {
                "v1":  [round(x1,4), round(y1,4)],
                "v2":  [round(x2,4), round(y2,4)],
                "sum": [round(rx,4), round(ry,4)],
                "mag": round(mag, 4),
            }
        except Exception as e:
            return {"error": str(e)}

    # ── PUNTO 5: Producto escalar ─────────────────────────
    def producto_escalar(self, x1: float, y1: float,
                         x2: float, y2: float) -> dict:
        """
        dot       = x1*x2 + y1*y2
        cos(theta) = dot / (|v1|*|v2|)
        """
        try:
            x1, y1, x2, y2 = float(x1), float(y1), float(x2), float(y2)
            dot  = x1*x2 + y1*y2
            mag1 = math.sqrt(x1**2 + y1**2)
            mag2 = math.sqrt(x2**2 + y2**2)

            if mag1 > 0 and mag2 > 0:
                cos_t = max(-1.0, min(1.0, dot / (mag1 * mag2)))
                ang   = math.degrees(math.acos(cos_t))

                if abs(ang - 90) < 0.01:
                    relacion = "Vectores PERPENDICULARES"
                elif ang < 0.01:
                    relacion = "Vectores PARALELOS (mismo sentido)"
                elif abs(ang - 180) < 0.01:
                    relacion = "Vectores ANTIPARALELOS"
                elif ang < 90:
                    relacion = "Ángulo agudo"
                else:
                    relacion = "Ángulo obtuso"
            else:
                ang      = None
                relacion = "Vector nulo — ángulo indefinido"

            return {
                "dot":      round(dot, 4),
                "mag1":     round(mag1, 4),
                "mag2":     round(mag2, 4),
                "angulo":   round(ang, 4) if ang is not None else None,
                "relacion": relacion,
            }
        except Exception as e:
            return {"error": str(e)}

    # ── PUNTO 6: Lanzamiento de proyectil ────────────────
    def proyectil(self, v0: float, theta_deg: float) -> dict:
        """
        R = (v0² * sin(2θ)) / g
        H = (v0*sin(θ))²    / (2g)
        t = 2*v0*sin(θ)     / g
        """
        try:
            v0        = float(v0)
            theta_deg = float(theta_deg)

            if v0 < 0:
                return {"error": "La velocidad debe ser ≥ 0"}
            if not (0 < theta_deg < 90):
                return {"error": "El ángulo debe estar entre 0° y 90° (exclusivo)"}

            theta = math.radians(theta_deg)
            R   = (v0**2 * math.sin(2 * theta)) / G
            H   = (v0 * math.sin(theta))**2 / (2 * G)
            t   = 2 * v0 * math.sin(theta) / G
            vx  = v0 * math.cos(theta)
            vy  = v0 * math.sin(theta)

            return {
                "R":  round(R,  4),
                "H":  round(H,  4),
                "t":  round(t,  4),
                "vx": round(vx, 4),
                "vy": round(vy, 4),
            }
        except Exception as e:
            return {"error": str(e)}


# ══════════════════════════════════════════════════════════
#  PUNTO DE ENTRADA
# ══════════════════════════════════════════════════════════
if __name__ == "__main__":
    api      = FisicaAPI()
    html_path = os.path.join(os.path.dirname(__file__), "ui.html")

    window = webview.create_window(
        title="Taller N°1 · Física Computacional",
        url=html_path,
        js_api=api,           # expone FisicaAPI a JavaScript
        width=1100,
        height=720,
        min_size=(800, 580),
        background_color="#06080f",
    )

    webview.start(debug=False)
