# El estado de la ciencia ciudadana en el mundo (prototipo)

Prototipo de una encuesta anónima y anual sobre el sector de la ciencia ciudadana: quién la hace, cuánta ciencia hay dentro, quién decide, con qué herramientas, cuánto se cobra y qué la frena.

Publicado en <https://frasanz.github.io/encuesta-ciencia-ciudadana/> (GitHub Pages sirve la raíz de `main`).

> Prototipo: las respuestas se guardan solo en el navegador y todas las cifras comparativas son datos de ejemplo.

## Qué hay en cada sitio

| Ruta | Qué es |
|---|---|
| `index.html` | La encuesta: una pregunta por pantalla y retrato final. Se edita a mano. Sirve para todos los idiomas. |
| `i18n/en.js` | Traducción al inglés de la encuesta: cada texto español con su equivalente. Se edita a mano. |
| `para-que.html`, `privacidad.html`, `datos.html`, `metodologia.html`, `preguntas.html`, `difundir.html`, `aviso-legal.html`, `resultados.html` | Páginas que acompañan a la encuesta. **Generadas**: no se editan a mano. |
| `en/` | Las mismas ocho páginas en inglés, con los mismos nombres. **Generadas**. |
| `paginas.css`, `og.png`, `vendor/` | Estilos de las páginas, imagen para redes, y tipografía, mapa y librerías servidas desde la propia web. |
| `docs/cuestionario_v6.md` | Cuestionario vigente: preguntas, opciones, lógica y titulares. |
| `docs/cuestionario_v6.en.md` | El cuestionario en inglés, para revisión. La fuente es el español. |
| `docs/paginas_v6.md` | Textos vigentes de las páginas auxiliares (fuente de los HTML). |
| `docs/paginas_v6.en.md` | Los mismos textos en inglés (fuente de los HTML de `en/`). |
| `docs/historico/` | Versiones cerradas: cuestionario v4 y v5, páginas v5 y la propuesta de cambios de la v5. |
| `tools/paginas.py` | Genera las ocho páginas en cada idioma a partir de `docs/paginas_v6.md` y `docs/paginas_v6.en.md`. |
| `bibliografia/` | Artículos analizados, extracciones verificadas y síntesis. Los PDF (`bibliografia/pdf/`) no se suben. |

## Regenerar las páginas

```
python3 tools/paginas.py
```

Desde cualquier carpeta; escribe los HTML españoles en la raíz y los ingleses en `en/`.

## Al abrir una versión nueva

1. Mover `docs/cuestionario_vN.md` y `docs/paginas_vN.md` a `docs/historico/`.
2. Copiarlos a `docs/` como `_vN+1.md` y actualizar el nombre en `tools/paginas.py`.
3. Hacer lo mismo con las versiones inglesas (`.en.md`).

## Idiomas

La encuesta se ve en español o en inglés. El idioma sale, por este orden, de `?lang=en` o `?lang=es` en la dirección, de lo que se eligió la última vez y del idioma del navegador (español si empieza por `es`; inglés en el resto). El botón de la cabecera lo cambia en cualquier momento sin perder las respuestas.

- **Las respuestas se guardan siempre con su texto en español**, sea cual sea el idioma que se vea. Así los saltos entre preguntas y las comparativas no dependen del idioma.
- Al cambiar un texto en `index.html` hay que cambiar también su clave en `i18n/en.js`; si falta, ese texto se ve en español. Para revisarlo, abrir la encuesta con `?lang=en` y ejecutar en la consola `ccI18nCheck()` (textos de preguntas sin traducir) y `[...ccI18nMissing]` (lo que ha faltado en las pantallas visitadas).
- Las frases de la tarjeta para compartir en inglés están al final de `i18n/en.js` (`cp`).
- Las páginas llevan en la cabecera un enlace a la misma página en el otro idioma.
- Para añadir un idioma: un `i18n/<idioma>.js` nuevo, su `<script>` y su nombre en `LANGS` en `index.html`, y un bloque más en `L` en `tools/paginas.py` con su `docs/paginas_vN.<idioma>.md`.
