# El estado de la ciencia ciudadana en el mundo (prototipo)

Prototipo de una encuesta anónima y anual sobre el sector de la ciencia ciudadana: quién la hace, cuánta ciencia hay dentro, quién decide, con qué herramientas, cuánto se cobra y qué la frena.

Publicado en <https://frasanz.github.io/encuesta-ciencia-ciudadana/> (GitHub Pages sirve la raíz de `main`).

> Prototipo: las respuestas se guardan solo en el navegador y todas las cifras comparativas son datos de ejemplo.

## Qué hay en cada sitio

| Ruta | Qué es |
|---|---|
| `index.html` | La encuesta: una pregunta por pantalla y retrato final. Se edita a mano. |
| `para-que.html`, `privacidad.html`, `datos.html`, `metodologia.html`, `preguntas.html`, `difundir.html`, `aviso-legal.html`, `resultados.html` | Páginas que acompañan a la encuesta. **Generadas**: no se editan a mano. |
| `paginas.css`, `og.png`, `vendor/` | Estilos de las páginas, imagen para redes, y tipografía, mapa y librerías servidas desde la propia web. |
| `docs/cuestionario_v6.md` | Cuestionario vigente: preguntas, opciones, lógica y titulares. |
| `docs/paginas_v6.md` | Textos vigentes de las páginas auxiliares (fuente de los HTML). |
| `docs/historico/` | Versiones cerradas: cuestionario v4 y v5, páginas v5 y la propuesta de cambios de la v5. |
| `tools/paginas.py` | Genera las ocho páginas a partir de `docs/paginas_v6.md`. |
| `bibliografia/` | Artículos analizados, extracciones verificadas y síntesis. Los PDF (`bibliografia/pdf/`) no se suben. |

## Regenerar las páginas

```
python3 tools/paginas.py
```

Desde cualquier carpeta; escribe los HTML en la raíz.

## Al abrir una versión nueva

1. Mover `docs/cuestionario_vN.md` y `docs/paginas_vN.md` a `docs/historico/`.
2. Copiarlos a `docs/` como `_vN+1.md` y actualizar el nombre en `tools/paginas.py`.
