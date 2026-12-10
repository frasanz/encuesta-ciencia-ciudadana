# Encuesta mundial de ciencia ciudadana — Cuestionario v4

**Foco principal:** motivaciones y abandono.
**Público:** cualquier persona que haga **o haya hecho** ciencia ciudadana (coordinación, investigación, voluntariado, tecnología…). Quien ya lo dejó ve las preguntas en pasado.
**Duración:** 23–29 preguntas según los saltos · ≈ 7–8 min.
**Anónima:** sin nombre, email ni IP. Las preguntas sensibles tienen "Prefiero no decirlo".

## Titulares que debe permitir

| # | Titular | Preguntas clave |
|---|---|---|
| T1 | Qué mueve a la gente | motivos, motivo1, empezar, valorado, modo |
| T2 | Por qué se va la gente (y qué la retiene) | dejado, porque, frena, futuro, retorno |
| T3 | Quién hace ciencia ciudadana | rol, otrosroles, anios, pais, formacion, perfil, fases, publica |
| T4 | Condiciones y perfil socioeconómico | horas, pago, sueldo, ingresos, justo, perfil (situación laboral, entorno) |
| T5 | El ánimo del sector | feliz, cambiar |

Cruces estrella: **motivación × abandono**, **retorno de resultados × intención de seguir**, **años de experiencia × felicidad**, **cobra/no cobra × motivos para dejarlo**, **fases en las que participa (contributivo / colaborativo / cocreado) × motivación y abandono**.

---

## 1. Sobre ti

| id | Pregunta | Tipo | Opciones | Lógica |
|---|---|---|---|---|
| rol | ¿Cuál es tu papel principal en la ciencia ciudadana? | Una | Coordino proyectos · Investigo · Participo como voluntario/a · Tecnología y desarrollo · Educación y divulgación · Gestión pública o financiación · Otro | Si ya no participa, el que tenía |
| otrosroles | ¿Tienes otros papeles en ciencia ciudadana? | Varias | Los mismos roles menos el principal · Otro · Ninguno, solo el principal (excluyente) | Se adapta al rol principal |
| anios | ¿Cuánto tiempo llevas haciendo ciencia ciudadana? | Una + comparativa | Menos de 1 año · 1–3 · 3–5 · 5–10 · 10–20 · 20–30 · Más de 30 | Si lo dejó, cuánto tiempo estuvo |
| pais | ¿Desde dónde participas? | Mapa + buscador | Lista de países | Define la moneda y las franjas de sueldo e ingresos |
| formacion | ¿Cuál es tu formación principal? | Una | Ciencias naturales · Ciencias de la salud · Ingeniería y tecnología · Ciencias sociales · Humanidades y artes · Educación · Sin formación científica formal · Otra | |
| perfil | Edad, género, situación laboral y entorno (misma pantalla) | Una por grupo, opcional | Edad: 18–24 · 25–34 · 35–44 · 45–54 · 55–64 · 65+ · Prefiero no decirlo. Género: Mujer · Hombre · No binario · Otro · Prefiero no decirlo. Situación laboral: Trabajo · Estudio · Jubilado/a · En paro · Otra · Prefiero no decirlo. Dónde vives: Ciudad grande · Ciudad mediana o pequeña · Pueblo o zona rural · Prefiero no decirlo | |

## 2. Tus proyectos

| id | Pregunta | Tipo | Opciones | Lógica |
|---|---|---|---|---|
| nproy | ¿En cuántos proyectos participas ahora mismo? | Una + comparativa | Uno · 2–3 · 4–10 · Más de 10 · Ahora mismo en ninguno | «Ninguno» activa el modo pasado (ver abajo) |
| temas | ¿Sobre qué temas son tus proyectos? | Varias + buscador + añadir | Biología y ecología · Medio ambiente: aire, agua, ruido, residuos · Ciencias de la Tierra y clima · Agricultura, alimentación y veterinaria · Medicina y salud · Psicología y ciencias cognitivas · Astronomía y física · Química · Matemáticas y estadística · Ingeniería y tecnología · Informática y datos · Sociedad, economía y derecho · Lengua, comunicación y cultura · Arte, historia, filosofía y religión | Versión reducida de PPSR Core (ver abajo) |
| fases | ¿En qué fases de los proyectos participas? | Varias + comparativa | Elegir la pregunta de investigación · Diseñar el método · Recoger datos · Analizar los datos · Interpretar los resultados · Comunicar los resultados | Permite clasificar en contributivo / colaborativo / cocreado |
| modo | ¿Cómo te gusta participar? (tres en una pantalla) | Una por grupo, opcional | Dónde: Desde casa, con el ordenador o el móvil · Al aire libre o sobre el terreno · Las dos cosas. Con quién: Por mi cuenta · En grupo · Las dos cosas. Con qué ritmo: En actividades puntuales (bioblitz, eventos…) · De forma continuada · Las dos cosas | Solo si participa como voluntario/a (papel principal u otro papel) |
| stack | ¿Qué herramientas usas? | Varias + buscador + añadir | Plataformas, datos y análisis, sensores, comunicación | En el análisis, Natusfera se unifica con iNaturalist. La IA se pregunta aparte |
| ia | ¿Usas inteligencia artificial en tu actividad de ciencia ciudadana? | Una + comparativa | No, nunca · Alguna vez · Cada semana · A diario · No lo sé | Frecuencia en lugar de horas: las horas de IA son difíciles de estimar (mucha va integrada en las apps) |
| iapara | ¿Para qué usas la IA en tu actividad de ciencia ciudadana? | Varias + comparativa | Identificar especies u objetos · Analizar datos · Programar · Escribir, traducir o comunicar · Buscar información o aprender · Diseñar proyectos o materiales · Otro | Solo si usa IA |

**Temas (PPSR Core).** Las 14 opciones agrupan las 18 áreas del vocabulario `projectScienceType` de PPSR Core (v2020.0): Biological Sciences → Biología y ecología; Environmental Sciences → Medio ambiente; Earth Sciences → Tierra y clima; Agricultural and Veterinary → Agricultura…; Medical and Health → Medicina y salud; Psychology and Cognitive → Psicología…; Physical Sciences (incluye astronomía) → Astronomía y física; Chemical → Química; Mathematical + Statistics → Matemáticas y estadística; Engineering + Technology → Ingeniería y tecnología; Information and Computing → Informática y datos; Studies in Human Society + Law → Sociedad, economía y derecho; Language, Communication and Culture → Lengua…; Art Theory + Philosophy and Religious Studies → Arte, historia, filosofía y religión. Así los datos se pueden cruzar con los catálogos de proyectos que usan PPSR Core.

**Modo pasado.** Si en *nproy* responde «Ahora mismo en ninguno», *temas, fases, modo, stack, retorno, futuro, horas* y *pago* se muestran en pasado, y *frena* («¿Qué te haría dejarlo hoy?») no aparece.

## 3. Motivaciones

| id | Pregunta | Tipo | Opciones | Lógica |
|---|---|---|---|---|
| motivos | ¿Qué te motiva a hacer ciencia ciudadana? | Varias | Contribuir a la ciencia · Proteger la naturaleza · Aprender · Curiosidad y diversión · Comunidad · Mejorar mi entorno · Influir en decisiones públicas · Aire libre · Crecer profesionalmente · Es mi trabajo · Reconocimiento | |
| motivo1 | Y si tuvieras que quedarte con una sola… | Una + comparativa | Las marcadas en *motivos* | Solo si marcó 2 o más |
| empezar | ¿Cómo empezaste? | Una + comparativa | Me lo propuso alguien · Universidad o trabajo · Redes o medios · Evento o taller · Por mi cuenta · Colegio o hijos/as · Otro | |
| valorado | ¿Qué te gustaría recibir a cambio de tu aportación? | Varias | Ver resultados · Que me den las gracias · Aparecer en publicaciones · Formación · Encuentros presenciales · Reconocimiento formal · Ver cambios en mi entorno · Uso en decisiones públicas · Nada en especial | |
| retorno | ¿Sabes qué ha pasado con los datos o el trabajo que has aportado? | Una + comparativa | Sí, resultados concretos · Algo, por encima · No, nunca · No aplica | |
| publica | ¿Has firmado alguna vez una publicación científica con revisión por pares surgida de un proyecto de ciencia ciudadana? | Una + comparativa | Sí, una · Sí, varias · No, pero aparezco en los agradecimientos o en un nombre colectivo · No · No lo sé | |

## 4. Seguir o dejarlo

| id | Pregunta | Tipo | Opciones | Lógica |
|---|---|---|---|---|
| dejado | ¿Has dejado alguna vez un proyecto? | Una + comparativa | Sí, más de uno · Sí, uno · No, nunca | |
| porque | ¿Por qué lo dejaste? | Varias | Falta de tiempo · El proyecto terminó · No sabía para qué servían mis datos · Falta de reconocimiento · Problemas con la tecnología · Mala comunicación · Fin de la financiación · No me sentía parte del grupo · Cansancio · Cambié de intereses · Me mudé | Solo si *dejado* = Sí |
| frena | ¿Qué te haría dejarlo hoy? | Varias | Mismas causas en futuro + "Nada, no pienso dejarlo" | |
| futuro | ¿Seguirás dentro de 5 años? (en modo pasado: ¿Harás…?) | Una + comparativa | Seguro que sí · Probablemente sí · No lo sé · Probablemente no · Seguro que no | |

*porque* (lo que pasó) y *frena* (lo que podría pasar) usan casi las mismas opciones a propósito, para poder comparar el abandono real con el abandono que la gente teme.

## 5. Tiempo y dinero

| id | Pregunta | Tipo | Opciones | Lógica |
|---|---|---|---|---|
| horas | ¿Cuánto tiempo le dedicas a la ciencia ciudadana? | Una + comparativa | Unas pocas veces al año · Unas horas al mes · Unas horas a la semana · Media jornada · Jornada completa o más | |
| pago | ¿Cobras por tu trabajo en ciencia ciudadana? | Una + comparativa | 1 Sí, a tiempo completo · 2 Sí, parte de mi trabajo · 3 Becas o contratos puntuales · 4 No, voluntario/a · 5 No, y me cuesta dinero · Prefiero no decirlo | Ayuda: quien cobra y además es voluntario/a fuera del trabajo elige la 2 |
| sueldo | Opciones 1 y 2: ¿Cuál es tu sueldo bruto anual aproximado? (el total, no solo la parte de ciencia ciudadana). Opción 3: ¿Cuánto recibes al año por ciencia ciudadana? | Franjas adaptadas | 7 franjas + Prefiero no decirlo | Solo si *pago* = 1, 2 o 3 |
| ingresos | ¿Cuáles son los ingresos anuales de tu hogar, aproximados? | Franjas adaptadas | 7 franjas + Prefiero no decirlo | Solo si *pago* = 4 o 5. Perfil socioeconómico |
| justo | ¿Te parece justo lo que cobras? | Una + comparativa | Sí, totalmente · Más o menos · No mucho · Nada justo · Prefiero no decirlo | Solo si *pago* = 1, 2 o 3 |

Con «Prefiero no decirlo» en *pago* no se pregunta ni sueldo ni ingresos.

### Cómo funcionan las franjas de sueldo

- Las franjas se definen una sola vez en **dólares internacionales (PPA)**: <10k · 10–20k · 20–35k · 35–50k · 50–75k · 75–100k · >100k.
- Se convierten a la moneda local con el **factor de paridad de poder adquisitivo** del país elegido y se redondean a cifras limpias. Por ejemplo, en España: <6.000 € · 6.000–12.000 € · … · >60.000 €. En México: <100.000 MXN · …
- Se guarda **el índice de franja**, no la cifra, así que dos respuestas de países distintos son comparables directamente.
- Si el país no está en la tabla, se muestran en USD. La persona también puede cambiar a USD si lo prefiere.
- **Ingresos del hogar:** usan las mismas franjas por ahora. Hay que revisar si conviene subirlas, porque suman a varias personas.
- **Pendiente:** los factores del prototipo son aproximados. Para la versión real hay que usar la tabla completa del Banco Mundial (indicador PA.NUS.PPP), y tratar aparte los países con inflación muy alta (Argentina, Turquía, Nigeria…).

## 6. Para terminar

| id | Pregunta | Tipo | Opciones | Lógica |
|---|---|---|---|---|
| feliz | ¿Cómo de feliz estás con la ciencia ciudadana? | Deslizador 0–10 + comparativa | | |
| cambiar | Si pudieras cambiar una sola cosa, ¿qué sería? | Abierta, opcional (máx. 500 caracteres) | | |
| canal | ¿Cómo te has enterado de esta encuesta? | Una | Asociación · Un proyecto · Redes · Lista de correo · Me la pasó alguien · Otro | Control de sesgos de difusión |

---

## Cambios en la v4 (comentarios de Maite y Fermín)

- **Público ampliado** a quien *haya hecho* ciencia ciudadana, con modo pasado si ya no participa en ningún proyecto.
- **Años de experiencia**: franjas sin solapes (10–20, 20–30, más de 30).
- **Perfil**: se añaden situación laboral y entorno urbano/rural en la misma pantalla.
- **Temas**: lista reducida de PPSR Core, con buscador para añadir los que falten.
- **Nuevas**: *fases* del proyecto, *modo* de participar (solo voluntariado), uso de *IA* y para qué, y *publica* (publicación revisada por pares).
- **valorado**: ahora solo pregunta qué le gustaría recibir; antes mezclaba lo que tiene con lo que querría.
- **Horas**: franjas en lugar del deslizador semanal, que no servía para el voluntariado esporádico.
- **Sueldo**: el sueldo total para profesionales, lo recibido por becas o contratos para la opción 3 e ingresos del hogar para el voluntariado.
- **Resumen tras cada sección**: pantalla «Así encajas en…» con las respuestas de esa sección comparadas con las del resto, cuántas preguntas se respondieron y un dato curioso de la historia de la ciencia ciudadana. Al final se mantiene el retrato completo.
- **Retrato en PDF**: botón «Descargar mi retrato en PDF» con la impresión del navegador (sin terceros). El PDF no incluye el código de respuesta.

## Cambios en la v3

- **Nueva sección "Seguir o dejarlo"**: abandono real, por qué, qué lo provocaría y la intención de seguir.
- **Motivaciones ampliada** con *cómo empezaste*, *qué te hace sentir valorado* y *retorno de resultados*, que sustituye a la vaga "¿tienes impacto?".
- **Background**: años de experiencia, formación, edad y género.
- **Herramientas** pasa a "Tus proyectos". Se quita "¿Qué haces en ellos?" porque se solapa con el rol.
- **"¿Cobras?"** pasa a "Tiempo y dinero". Se añade "¿Te parece justo?".
- **Se quita el ranking de prioridades**, que no sirve al foco elegido.
- **Se añaden la pregunta abierta y la del canal**.

## Pendiente de decidir

- Traducciones (mínimo EN, ES, FR, PT) y adaptación cultural de "voluntario/a".
- Si se pregunta por el **tipo de organización** (universidad, ONG, administración…). Sería útil para T4 pero alarga la encuesta.
- Validación con 10–15 personas de 3–4 países antes del lanzamiento.

## Feedback: tras cada sección y al final ("Tu retrato")

- **Dentro de una sección no se muestra ninguna comparativa**, para no influir en las preguntas de esa sección.
- **Al terminar cada sección** (menos la última, que lleva directamente al retrato) hay una pantalla «Así encajas en…» con las comparativas de esa sección y un dato curioso.
- **Riesgo asumido:** ver las comparativas de una sección puede influir en las siguientes (por ejemplo, las de *Motivaciones* en *Seguir o dejarlo* o en la felicidad). Conviene tenerlo en cuenta en el análisis y comprobarlo en el piloto.
- En la portada se avisa: "Tras cada sección, cómo encajas; al final, tu retrato completo".
- Pantalla final:
  1. **Hasta 4 frases destacadas**: las respuestas en las que la persona es más minoritaria (p. ej. "Eres del 14 % que lleva más de 10 años…").
  2. **Una sección por bloque** con las comparativas y la respuesta propia marcada como "Tú".
  3. **El sueldo se compara con el país** (o con quienes responden en USD), nunca con el mundo.
  4. Aviso de datos provisionales y de que el informe se publicará en abierto.

## Compartir el resultado

- Junto al retrato (a la derecha en pantalla ancha, arriba en el móvil) hay una **tarjeta para compartir**, cuadrada o apaisada.
- La persona elige la frase: las 4 más distintivas aparecen destacadas y se pueden tocar para ponerlas en la tarjeta, o se recorren todas con las flechas.
- **La tarjeta nunca incluye sueldo, edad, género ni si cobra.**
- Para compartir: menú nativo del móvil con la imagen adjunta, descargar la imagen, copiar el texto, y botones a LinkedIn, X, Bluesky y WhatsApp con el texto y el enlace ya escritos.
- El enlace de la encuesta tiene imagen de vista previa (`og.png`) para cuando se pega en cualquier red.

## Cambios tras la revisión ética

- **Pantalla "Antes de empezar"** con la información esencial, la información completa desplegable y dos casillas obligatorias: mayoría de edad y consentimiento. Los datos de la entidad están marcados para completar.
- **Filtro de edad al principio**: quien tiene menos de 18 años termina con un agradecimiento y no se guarda nada. Se quita "Menos de 18" de la pregunta de edad.
- **Todas las preguntas se pueden saltar** con "Saltar pregunta".
- **Los deslizadores empiezan sin valor**: no se registra nada hasta que la persona mueve el control.
- **Sin terceros**: tipografía, librerías y mapa se sirven desde la propia web, así que nadie más recibe la IP.
- **Textos corregidos**: "no guardamos tu IP" en lugar de "anónima"; "Tu respuesta nunca se publicará de forma individual"; "Nada, no pienso dejarlo".
- **Al final**: código de respuesta para pedir la eliminación y botón para borrar las respuestas del dispositivo.
- **Tamaño mínimo de grupo** para las comparativas (10 respuestas; 30 para sueldo por país), a aplicar en la versión con datos reales.
