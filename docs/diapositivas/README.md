# Diapositivas — Máquinas de Turing

Baraja de 19 diapositivas (16:9, 1280×720) para la defensa del proyecto.
Publicada en <https://eljosek.github.io/turing-lab/diapositivas/>.
Sigue los tiempos y las demos de [`../GUIONES_VIDEO.md`](../GUIONES_VIDEO.md):

| Bloque | Diapositivas | Responsable | Tiempo |
|---|---|---|---|
| Apertura y recorrido | 01–02 | Todos | 0:00–0:45 |
| Qué es computar | 03–07 | Darwin Tovar | 0:45–4:15 |
| Determinismo | 08–10 | Felipe Gonzales | 4:15–7:45 |
| Multicinta | 11–13 | Jose Herrera | 7:45–11:15 |
| Chomsky, ingeniería y cierre | 14–19 | Cristian Pescador / Todos | 11:15–15:30 |

## Archivos

- `index.html` — baraja completa, sin dependencias ni build. Las ocho capturas
  del simulador van incrustadas como data URI, así que el archivo se puede
  mover o publicar solo.
- `Maquinas-de-Turing-Diapositivas.pdf` — exportación de las 19 diapositivas.
- `../../scripts/embed_slides.py` — vuelve a incrustar las capturas desde
  `../latex/img/` después de actualizarlas.

Las tipografías (Instrument Serif, Inter y JetBrains Mono) se cargan desde
Google Fonts. Para grabar sin internet, abre la baraja una vez con conexión o
sustituye el `@import` por fuentes locales.

## Controles

| Tecla | Acción |
|---|---|
| `→` `↓` `Espacio` `Av Pág` | Siguiente diapositiva |
| `←` `↑` `Re Pág` | Diapositiva anterior |
| `Inicio` / `Fin` | Primera / última |
| `N` | Notas del presentador (guion por diapositiva) |
| `O` | Vista general de las 19 miniaturas |
| `F` | Pantalla completa |
| `H` | Ocultar la interfaz (solo la diapositiva) |
| `P` | Imprimir o guardar como PDF |
| `?` | Ayuda de atajos |
| `Esc` | Cerrar notas, índice o ayuda |

El cronómetro de la barra inferior arranca al abrir la baraja. La URL acepta
`#n` para abrir directamente una diapositiva (por ejemplo `#14`).

## Regenerar el PDF

Desde esta carpeta, con Edge instalado:

```powershell
& 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe' `
  --headless=new --disable-gpu --no-pdf-header-footer `
  --print-to-pdf="Maquinas-de-Turing-Diapositivas.pdf" `
  "file:///RUTA/COMPLETA/docs/diapositivas/index.html"
```

El CSS de impresión usa `@page { size: 1280px 720px; margin: 0 }` y una página
por diapositiva. Comprueba que el resultado tenga exactamente 19 páginas:

```powershell
pdfinfo Maquinas-de-Turing-Diapositivas.pdf | Select-String 'Pages|Page size'
```
