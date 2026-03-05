# Taller N°1 · Física Computacional — App de Escritorio

## Estructura del proyecto

```
taller_fisica/
├── app.py       ← script principal Python (ejecutar este)
├── ui.html      ← interfaz visual (no abrir directamente)
└── README.md
```

## Instalación (una sola vez)

```bash
pip install pywebview
```

> En Linux también puede necesitar:
> ```bash
> sudo apt install python3-gi python3-gi-cairo gir1.2-gtk-3.0 gir1.2-webkit2-4.0
> ```

## Ejecución

```bash
python app.py
```

Se abrirá una ventana de escritorio con la interfaz completa.

## ¿Cómo funciona la integración?

```
  [ui.html]                         [app.py]
  JavaScript                        Python
  ──────────────────────────────────────────
  calcP1()
    └─ window.pywebview.api  ──────► FisicaAPI.caida_libre(h)
         .caida_libre(h)                └─ math.sqrt(2*h/G)
         .then(result => ...)  ◄──────  return {"tiempo": t, ...}
              └─ muestra en pantalla
```

- `app.py` define la clase `FisicaAPI` con un método por ejercicio.
- `ui.html` llama esos métodos con `await window.pywebview.api.<método>()`.
- pywebview actúa como puente entre ambos.
