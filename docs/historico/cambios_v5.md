# Encuesta mundial de ciencia ciudadana: cambios propuestos para la v5

> **Nota:** la estructura de preguntas de este documento quedó sustituida por `cuestionario_v5.md` («El estado de la ciencia ciudadana en el mundo»), que reduce el peso de motivaciones y abandono. Siguen valiendo las secciones de consentimiento, páginas, datos abiertos, calendario y análisis de la literatura.

Propuesta de trabajo, 13/12/2026. Nada de esto está implementado todavía: el prototipo y `cuestionario_v4.md` siguen en la v4.

## Qué he leído

- La pestaña «Cuestionario v4» del documento de trabajo, entera, con el texto que Maite añadió dentro (la pregunta 23 sin formato y la nota «añadir pregunta condicional si lo has dejado totalmente»).
- Los 22 comentarios y las 9 sugerencias del documento. Cinco comentarios están anclados en la v4: el de Maite sobre «formación científica», los dos de «contrastar ítems con bibliografía» (motivaciones y abandono), y los dos de Fermín (la pregunta «¿Qué te ha aportado participar?» y las recomendaciones de Laptain et al.).
- Los dos documentos que subió Maite a la unidad compartida: su revisión «Motivaciones, continuidad y abandono en la ciencia ciudadana (2006–2026)», con el banco de 106 motivaciones (M01–M106), 58 razones de abandono (A01–A58) y 26 condiciones de continuidad (C01–C26); y el de Fermín, «Revisión del cuestionario v4 frente a la literatura», con los puntos que hay que comprobar.
- Laptain, Pateman, Pocock y Archer (2026), *How to Evaluate Participant Demographics in Citizen Science* (CSTP, doi 10.5334/cstp.999): el artículo completo, no sus suplementos.

Límite de esta propuesta: del resto de la bibliografía solo conozco lo que dicen de ella los documentos de Maite y Fermín. No he leído esos artículos, así que las referencias de abajo indican de dónde sale cada cambio, no una comprobación mía de cada estudio.

## Filosofía de la v5

La v4 respondía a comentarios sueltos. La v5 cambia el criterio: cada pregunta tiene que poder defenderse ante quien revise el informe.

1. **Cada ítem tiene origen.** Las listas de motivaciones y de abandono dejan de ser propias y pasan a ser una reducción del banco de Maite: una opción por dimensión conceptual, con sus códigos M y A. No es una escala psicométrica y no se presentará como tal; es un inventario de una opción por constructo, comparable con Raddick (2013), Levontin (2022) y Pelacho (2025).
2. **El abandono se mide directamente y por estados.** No es lo mismo participar de vez en cuando, estar en pausa, dejar un proyecto, dejar la ciencia ciudadana o que el proyecto se acabe. La v4 lo mezclaba.
3. **Empezar y seguir son cosas distintas.** La literatura (Rotman, Larson, Etter, Pelacho) coincide en que el motivo de entrada y el de continuidad difieren, y en que lo que predice la continuidad es si se cumple lo que la persona esperaba.
4. **Los datos personales, al final, los mínimos y separados.** Siguiendo a Laptain et al.: demografía al final, «Prefiero describirlo» en lugar de «Otro», categorías estándar y almacenamiento separado.
5. **Cada pregunta nueva se paga.** Objetivo: mediana por debajo de 10 minutos en el piloto. Hay una lista de recortes preparada por si no se cumple.
6. **Las limitaciones se diseñan, no solo se declaran.** El efecto de las comparativas por sección se mide con un grupo de control; el sesgo de supervivencia se reduce buscando activamente a quien lo dejó.
7. **Es una encuesta mundial.** Se evita lo que no viaja bien entre culturas: orden de opciones que favorece a la mayoría, etnia, y el término «formación científica».
8. **Sin perder la gracia.** Sigue siendo una pregunta por pantalla, con comparativas y datos curiosos. El sueldo por país, al estilo de la encuesta de Stack Overflow, sigue siendo el corazón de la encuesta: no se diluye entre la demografía.

## Cambios

### 1. Estructura y orden

| Cambio | Por qué | Origen |
|---|---|---|
| Edad, género, situación laboral, entorno y nivel de estudios pasan al final. El papel y el país se quedan al principio: el mapa es un buen arranque y el país hace falta para las franjas de sueldo. Orden nuevo: Sobre ti (papel, experiencia, país) → Tus proyectos → Motivaciones → Lo que recibes → Seguir o dejarlo → Tiempo y dinero → Unos datos más sobre ti. | Lo habitual es ir de lo sencillo a lo profundo y dejar la demografía al final (Laptain 2026, p. 5). | Fermín; Laptain |
| «¿Cuánto tiempo le dedicas?» sube a «Tus proyectos». | Describe la participación, no la economía, y se cruza con motivaciones (Lowe 2025). | Revisión de Fermín |
| Listas largas de respuesta múltiple (motivaciones, razones, temas): orden aleatorio por persona, con «Ninguna» y «Prefiero describirlo» fijas al final. | Evita que las primeras opciones salgan más marcadas. El orden alfabético que pide Laptain cambia con cada idioma y no corrige ese sesgo. | Fermín; Laptain |
| Categorías demográficas sin orden natural (género, situación laboral): orden alfabético. | Poner primero la categoría mayoritaria refuerza la idea de que es la normal. | Laptain |
| Todos los «Otro» pasan a «Prefiero describirlo con mis palabras», con campo de texto. | «Otro» separa a quien no encaja. | Fermín; Laptain |
| Limpieza del documento: la pregunta 23 de Maite se integra (ver punto 3), se corrige la numeración y se recalcula el rango de preguntas. | Hoy hay 31 preguntas numeradas y el texto dice «entre 23 y 29». | Revisión de Fermín |

### 2. Tu papel y tus proyectos

| Pregunta | Cambio | Por qué |
|---|---|---|
| P1 papel principal | Se queda como está (decisión tuya). Solo cambia «Otro». | — |
| P2 otros papeles | Se acepta la sugerencia de Maite: «Si ya no participas, los que tenías». | Maite |
| **Nueva: situación actual** | «¿Cuál es tu situación ahora en la ciencia ciudadana?»: Participo con regularidad · Participo de vez en cuando · Estoy en una pausa y pienso volver · Lo he dejado. | Sustituye a la P23 de Maite y a «Ahora mismo en ninguno», que hacían lo mismo en dos sitios. Distingue a quien participa a ratos de quien abandona (Eveleigh 2014; Aristeidou 2017; estados del apartado 8 de Maite). |
| P7 número de proyectos | Solo si participa ahora; desaparece «Ahora mismo en ninguno». | El modo pasado lo activa «Lo he dejado». En pausa se pregunta por los proyectos «de antes de la pausa». |
| P9 fases | Se añade «Ninguna de estas». La clasificación contributivo, colaborativo o cocreado se calcula con la regla de Shirk et al. (2012), que se escribirá en el plan de análisis. | Quien financia o gestiona no encaja en ninguna fase. |
| P11 herramientas | Sin cambios. Primera candidata a recorte. | Es la más larga y la menos ligada a los titulares. |
| P12–13 IA | Sin cambios. Se declara exploratoria: apenas hay literatura (Lotfian 2021). | Revisión de Fermín |

### 3. Motivaciones

| Pregunta | Cambio | Por qué |
|---|---|---|
| P14 qué te motiva | Lista nueva de 17 opciones, una por dimensión del banco de Maite (abajo). Sale «Es mi trabajo», que es un papel y ya se pregunta en «¿Cobras?». Se añade versión en pasado. | Maite y Fermín pedían contrastar con bibliografía. Faltaban dimensiones enteras: interés por el tema, ayudar a la sociedad, reto, bienestar, enseñar. |
| P15 la principal | Pasa a «La que hoy te hace seguir» (en pasado: «La que más te hacía seguir»). | Es la pregunta de motivo principal de Raddick (2013), ahora referida a la continuidad. |
| **Nueva: motivo de entrada** | «¿Empezaste por esa misma razón?» Sí · No → elige una de la lista. | Permite comparar entrada y continuidad con una pantalla, como Larson (2020): en Christmas Bird Count el motivo principal cambia del inicio a la continuidad. |
| P16 cómo empezaste | Sin cambios, salvo «Otro». | Es el canal de entrada, no un motivo. |

Lista propuesta para P14, con el bloque del banco al que corresponde:

| Opción | Banco |
|---|---|
| Contribuir a la ciencia | M01–M09 |
| Me interesa el tema | M10–M13 |
| Curiosidad y descubrir cosas | M14–M17 |
| Aprender cosas nuevas | M18–M26 |
| Ayudar a otras personas y a la sociedad | M27–M34 |
| Proteger la naturaleza y el medio ambiente | M35–M41 |
| Conocer gente y sentirme parte de una comunidad | M42–M50 |
| Divertirme | M51–M54 |
| Desconectar y sentirme bien | M55–M57, M69–M71 |
| Estar al aire libre | M58–M59 |
| Ponerme a prueba | M61–M68 |
| Que se reconozca mi aportación | M74–M77 |
| Crecer en mi profesión o mis estudios | M81–M83 |
| Compartir lo que sé y enseñar | M84–M87 |
| Influir en decisiones públicas o dar voz a mi comunidad | M88–M89 |
| Ver mis estadísticas, retos o competir | M79–M80 |
| Mejorar mi barrio, mi salud o mi entorno | M41, M96 |

Quedan fuera a propósito: hábitos (M90–M93), motivos espirituales (M97) y notoriedad (M102–M103). Son minoritarios en la literatura y se recogen con «Prefiero describirlo».

### 4. Lo que recibes

Sección nueva, con preguntas que ya existían y dos añadidas.

| Pregunta | Cambio | Por qué |
|---|---|---|
| P17 qué te gustaría recibir | Sin cambios en el enunciado. Opciones revisadas con las condiciones de continuidad de Maite (C01–C26): se añaden «Que me digan si lo hago bien» (C10) y «Poder asumir más responsabilidad» (C11–C13). | Retroalimentación y progresión aparecen en Eveleigh, Jennett y Pelacho. |
| **Nueva: qué recibes ya** | «¿Cuáles de estas recibes ya?», solo con las opciones marcadas en la anterior. | Da la distancia entre lo esperado y lo recibido, que es lo que Etter (2023) y Pelacho (2025) relacionan con la continuidad. Resuelve el comentario de Fermín a la v3 («elegir una o dividirla en dos»). |
| P18 qué pasó con tus datos | Sin cambios. | Es «cerrar el ciclo» (Hall 2024) y uno de los cruces principales. |
| P19 publicaciones | Sin cambios. | — |
| **Nueva: qué te ha aportado** | La pregunta de Fermín: «¿Qué te ha aportado participar?» Más interés por el tema · Conocimientos · Habilidades de investigación · Confianza en que puedo hacer ciencia · Cambios en mis hábitos o en cómo cuido el entorno · Bienestar o salud · Capacidad para defender un problema ante instituciones · Nada en especial. | Cubre con una pantalla los tres temas ausentes de la v4: aprendizaje, bienestar y empoderamiento (Phillips 2018; Peltoniemi 2023; Ganesh 2026). |

### 5. Seguir o dejarlo

| Pregunta | Cambio | Por qué |
|---|---|---|
| P20 ¿has dejado algún proyecto? | Opciones: Sí, más de uno · Sí, uno · No, pero alguno terminó o dejó de tener actividad · No, nunca. Solo para quien participa ahora o está en pausa. | Separa el abandono voluntario del fin del proyecto, que Maite pide codificar aparte (A54). |
| P21 por qué lo dejaste | Lista nueva de 15 razones (abajo), con «Prefiero describirlo». | Faltaban salud, familia, aburrimiento, inseguridad, costes y confianza. |
| **Nueva: por qué dejaste la ciencia ciudadana** | Solo si «Lo he dejado» o «Estoy en una pausa». Misma lista, más «El proyecto terminó y no encontré otro». Quien la recibe no ve P20 ni P21. | Es la pregunta condicional que pedía Maite. |
| P22 qué te haría dejarlo | La misma lista en condicional, más «Que se acabe el proyecto o la financiación» y «Nada, no pienso dejarlo». | En la v4 las listas de P21 y P22 no eran paralelas y no se podían comparar. |
| P24 dentro de 5 años | Sin cambios. Se corrige la numeración. | — |
| P29 felicidad y P30 qué cambiarías | Bajan aquí, como cierre de la parte de experiencia. Felicidad con versión en pasado. | Deben ir antes de las preguntas personales. |

Lista única de razones, agrupada por los dos factores de Pelacho et al. (2025) más los bloques del banco:

| Opción | Banco | Factor |
|---|---|---|
| Falta de tiempo | A01, A10 | Limitaciones personales |
| Cambios en mi vida: trabajo, estudios, familia o mudanza | A02–A06, A09 | Limitaciones personales |
| Salud o exigencia física | A07, A33 | Limitaciones personales |
| Cansancio o desgaste | A08 | Limitaciones personales |
| Perdí el interés o me interesaron otras cosas | A11, A12, A17 | Interés |
| Tareas repetitivas o aburridas | A13–A15 | Interés |
| No era lo que esperaba | A16 | Interés |
| No estaba seguro/a de hacerlo bien | A19–A24 | Competencia |
| Problemas con la tecnología o las apps | A26, A27, A29 | Barreras |
| Me costaba dinero, material o desplazamientos | A28, A30, A31 | Barreras |
| No sabía para qué servían mis datos ni qué resultados había | A34–A39 | Fallos organizativos |
| No se reconocía mi aportación | A40, A41 | Fallos organizativos |
| No me sentía parte del grupo | A42–A45 | Fallos organizativos |
| Mala organización o falta de apoyo | A46–A50 | Fallos organizativos |
| Dejé de confiar en el proyecto o en cómo usaba los datos | A51–A53 | Confianza |

### 6. Tiempo y dinero, y unos datos más sobre ti

| Pregunta | Cambio | Por qué |
|---|---|---|
| P4 país | Se queda al principio, con el mapa. | Hace falta para las franjas y la moneda. Es la medida de ubicación menos detallada, como recomienda Laptain. |
| P6 género | «Otro» → «Prefiero describirlo». | Laptain |
| P6 situación laboral | Trabajo a tiempo completo · Trabajo a tiempo parcial · Estudio · Jubilado/a · En paro · Prefiero describirlo · Prefiero no decirlo. | Lista de Laptain, que separa jornada completa y parcial. |
| **Nuevo en P6: nivel de estudios** | Primaria o menos · Secundaria · Formación profesional o técnica · Grado universitario · Máster · Doctorado · Prefiero no decirlo (CINE/ISCED agrupada). | Es la variable habitual en los estudios de diversidad (Pateman 2021) y la v4 no la tenía. Pedido por Fermín. |
| P5 área de formación | Solo si tiene estudios postsecundarios. Desaparece «Sin formación científica formal». | Responde al comentario de Maite: «científica» confunde, y lo que quería decir esa opción lo mide ahora el nivel de estudios. |
| P27 ingresos del hogar | Se queda como en la v4: franjas adaptadas al país, solo para el voluntariado. | Los ingresos del hogar por franjas son la medida que usan otros estudios (Lowe 2025, p. 6) y permiten comparar. La alternativa «¿cómo llegas a fin de mes?» no tiene respaldo en la literatura revisada. |
| P25, P26 y P28 (cobras, sueldo, es justo) | Se quedan como en la v4, en su sección «Tiempo y dinero». Franjas fijadas en dólares internacionales (PPA), mostradas en la moneda del país con cifras redondas. La ayuda explica el propósito: «Como en la encuesta de Stack Overflow, para saber cuánto se paga por este trabajo en cada país. Nunca se publica tu respuesta individual.» | Es la parte que hace única a la encuesta: ningún artículo revisado pregunta por el sueldo de quien trabaja en ciencia ciudadana. Nadie ve dos preguntas de cifras: el sueldo solo lo ve quien cobra y los ingresos del hogar solo el voluntariado. Explicar el propósito reduce el rechazo en las culturas donde el dinero es tabú (Laptain 2026, p. 7). |
| Etnia y discapacidad | No se preguntan. | No hay estándar mundial de etnia y en Francia o Alemania no se puede recoger (Laptain 2026, pp. 7–8); la discapacidad es categoría especial del RGPD. La barrera física queda recogida en «Salud o exigencia física». Limitación: no se podrá comparar la diversidad con Pateman (2021), como señala el análisis de la literatura. |

### 7. Consentimiento y datos

| Cambio | Origen |
|---|---|
| La pantalla de consentimiento añade: quién recoge los datos (Fundación Ibercivis) y una persona de contacto con nombre; dónde se guardan y cuándo se borran; que se puede abandonar en cualquier momento y que, con el código de respuesta que se da al final, se puede pedir el borrado hasta que se publiquen los datos anonimizados; la base legal (consentimiento, art. 6.1.a RGPD) y la referencia de aprobación del comité de ética. | Fermín; Laptain |
| Se dice expresamente que los datos se publicarán en abierto y en qué forma. | Tu comentario: «publicamos el análisis y los datos crudos». Hoy el consentimiento no lo cubre. |
| Los datos demográficos se guardan en una tabla aparte, unida al resto por una clave aleatoria; el conjunto unido solo lo usa quien analiza. | Laptain |
| Reglas para los datos abiertos: países con pocas respuestas agrupados por región, sueldo solo en franjas y textos libres (incluidos los «Prefiero describirlo») sin publicar o recodificados. | Riesgo de señalar a una persona por combinación de respuestas. |

### 8. Método

| Cambio | Por qué |
|---|---|
| Un 15 % de las personas, al azar, no ve las pantallas «Así encajas en…» y solo recibe el retrato final. | Mide el efecto de las comparativas sobre las secciones siguientes en vez de asumirlo; no se puede comprobar en un piloto de 10–15 personas. El análisis de la literatura no encuentra estudios sobre este efecto: es una aportación propia. Los resultados principales se calculan con toda la muestra y se comprueba si cambian al quitar al grupo con comparativas. |
| Encuadre temporal único: quien está en pausa o lo ha dejado responde todas las preguntas de experiencia (qué recibía, qué pasó con sus datos, qué le aportó, felicidad) referidas a «cuando participabas». | Evita mezclar periodos en las respuestas de abandono (Pelacho 2025, p. 19; Pateman 2021, p. 4). Solo cambia el texto, no añade preguntas. |
| Difusión dirigida a quien lo dejó: pedir a los proyectos que envíen la encuesta también a sus usuarios inactivos. | El estudio del abandono sufre sesgo de supervivencia; en Pelacho (2025) el 64,6 % de la muestra seguía activa. |
| Los titulares se redactan como «entre quienes han respondido». | Muestra autoseleccionada y sin marco muestral mundial. La intención de seguir no es conducta. |
| Plan de análisis mínimo, antes del lanzamiento. Cuatro preguntas: qué distingue a quien lo dejó de quien sigue; si la distancia entre lo esperado y lo recibido se asocia con la intención de seguir; si el motivo de entrada y el de continuidad difieren según años y dedicación; si el perfil socioeconómico y el nivel de estudios varían por país y tipo de participación. | Pregunta 3 de Maite a la v3 y pendiente de la v4. |
| Plantilla del piloto: por cada pregunta, si se entiende, qué opción falta y si «voluntario/a» significa lo mismo en su país; más el tiempo total. | Pregunta 4 de Maite. |

## Páginas que acompañan a la encuesta

| Página | Contenido | ¿Obligatoria? |
|---|---|---|
| Para qué esta encuesta | Preguntas de investigación, quién la hace y la financia, calendario, qué se publicará y cuándo, contacto. | No; es la que convence para responder y difundir. |
| Privacidad (información RGPD) | Responsable y contacto (y DPD, si lo hay); finalidad y base legal (consentimiento, art. 6.1.a, con las garantías del art. 89); datos recogidos (sin nombre, email ni IP); conservación (datos brutos borrados a los 12 meses del cierre; conjunto anonimizado publicado sin límite); destinatarios (proveedor del servidor, en la UE); derechos (borrado con el código de respuesta hasta la publicación de los datos anonimizados; después ya no se puede identificar, art. 11); reclamación ante la AEPD; comité de ética y número de aprobación; uso de `localStorage` solo para guardar el progreso. | Sí: el consentimiento solo es válido con la información completa a un clic. |
| Datos abiertos | Qué se publica y qué no, licencia, repositorio, fecha, cómo se anonimiza. | Éticamente sí: hay que saberlo antes de responder. |
| Metodología y bibliografía | Cuestionario completo, justificación de cada pregunta con referencias, plan de análisis preregistrado y limitaciones. | No; da credibilidad científica. |
| Aviso legal | Titular del sitio (Fundación Ibercivis, NIF, domicilio, registro) y condiciones básicas de uso. Sustituye a unos «Terms of use», que no aportan nada en una encuesta anónima y gratuita. | Sí en España (LSSI, art. 10). |
| Preguntas frecuentes | ¿Es anónima? ¿Cuánto dura? ¿Y si ya no participo? ¿Por qué el sueldo? | No. |
| Ayúdanos a difundirla | Textos cortos por idioma, imágenes para redes, enlace con código de canal. | No; clave al difundir sin socios formales. |
| Resultados | Informe, datos y retrato agregado por país, tras el cierre. | — |

Sin banner de cookies: no hay analítica y `localStorage` es estrictamente necesario.

### Datos abiertos

- Licencia CC BY 4.0, en Zenodo con DOI.
- No se publican nunca los textos libres (incluidos los «Prefiero describirlo») ni cifras exactas de sueldo: solo franjas.
- Los países con menos de 10 respuestas se agrupan por región en los datos abiertos; el sueldo por país solo se compara con 30 respuestas o más, como ya fijaba la v4.
- Cuestionario y código del prototipo, publicados desde el lanzamiento.

## Calendario

Tres meses abierta, con fecha de cierre fijada de antemano. Dos meses se quedan cortos para una difusión mundial por oleadas y para llegar a quien ya lo dejó; más de tres pierde el impulso. Evitar que el periodo coincida con agosto o diciembre.

| Hito | Cuándo |
|---|---|
| Preregistro del plan de análisis (OSF) | Antes del lanzamiento |
| Encuesta abierta | Semanas 0–12 |
| Recordatorio a quienes la difunden | Semanas 4 y 8 |
| Limpieza y anonimización | Meses 1–2 tras el cierre |
| Datos abiertos | 2 meses tras el cierre |
| Informe | 4–6 meses tras el cierre |
| Borrado de los datos brutos | 12 meses tras el cierre |

Pendiente de Ibercivis: persona de contacto y DPD, comité de ética, ubicación del servidor y fecha de lanzamiento.

## Qué dice la literatura

Se analizaron 20 artículos (lista en `../../bibliografia/README.md`) con DeepSeek V4 Pro: una extracción por artículo con citas literales y página, y una síntesis final. De 678 citas, 676 se comprobaron contra el texto de los PDF; las 2 que no aparecen se descartaron. La síntesis completa está en `../../bibliografia/sintesis_deepseek.md`.

Lo que respalda: separar motivo de entrada, de continuidad y lo que se recibe; medir el abandono por estados; buscar a quien lo dejó; elegir una motivación principal (decisiva en Raddick 2013); aleatorizar las listas; «Prefiero no decirlo» y texto libre; demografía mínima, al final y separada; unos 10 minutos.

Lo que se ha cambiado por el análisis: se mantienen las franjas de ingresos del hogar, se fija un encuadre temporal único para quien lo dejó y se añade «Ver mis estadísticas, retos o competir» a las motivaciones.

Lo que no tiene respaldo, y se asume como decisión propia: el bloque de sueldo (es la novedad de la encuesta), la felicidad de 0 a 10, el horizonte de 5 años y «¿qué cambiarías?».

## Duración

| | v4 | v5 |
|---|---|---|
| Preguntas según saltos | 23–29 según el texto (31 numeradas) | 26–35 |
| Tiempo estimado | ≈ 8 min | ≈ 9–10 min |

Las cuatro preguntas nuevas condicionales (motivo de entrada, qué recibes ya, por qué dejaste la ciencia ciudadana, área de formación) son de un toque. Si la mediana del piloto pasa de 10 minutos, se recorta en este orden: herramientas reducidas a las plataformas, «¿Para qué usas la IA?», «¿Cómo empezaste?» y «¿Cómo te gusta participar?».

## Lo que se queda fuera

Propuestas de Fermín que no entran, para decirlo explícitamente en el informe como fuera de alcance:

- «¿Recomendarías hacer ciencia ciudadana?» (0–10) y «¿has animado a alguien?»: se solapan con felicidad e intención de seguir.
- Otros resultados firmados (congresos, informes, conjuntos de datos), datos abiertos, impacto en decisiones públicas y formación recibida: describen el proyecto más que a la persona. Candidatas a una segunda ola.
- Convertir las motivaciones en una escala con intensidad (CSMS de 58 ítems, VFI de 30): no cabe en 10 minutos y su fiabilidad fuera del contexto occidental está discutida (Ashepet 2024).
- Barreras para empezar (B01–B18 del banco): la encuesta no llega a quien nunca ha participado.
- Menores de 18 años.

## Decisiones tomadas

1. **Ingresos del hogar:** se quedan las franjas por país para el voluntariado, como en la v4.
2. **País:** al principio, con el mapa.
3. **Comparativas por sección:** las ve el 85 %; un 15 % al azar hace de grupo de control.
5. **Código de borrado:** al final se da un código para pedir que se borre la respuesta hasta que se publiquen los datos anonimizados.
4. **Sueldo:** en franjas adaptadas al país y en su moneda; sigue siendo el corazón de la encuesta.

Queda por decidir la longitud: la v5 crece unas 3–6 preguntas. Si hay que mantener los 8 minutos, se aplican los recortes de la lista.

## Pendiente que sigue abierto

- Persona de contacto, plazo de borrado y referencia del comité de ética para el consentimiento.
- Verificar los datos curiosos de cada sección.
- Tabla del Banco Mundial para las franjas de sueldo.
- Traducciones y adaptación cultural de «voluntario/a».
- Servidor para guardar respuestas y calcular las comparativas con datos reales.
- Redactar la justificación de cada pregunta con las citas verificadas de `../../bibliografia/extracciones_verificadas.json`.

## Referencias citadas

Todas proceden de los documentos de Maite y Fermín, que incluyen los DOI.

- Aristeidou, Scanlon y Sharples (2017). Profiles of engagement in online communities of citizen science participation.
- Ashepet et al. (2024). Assessing scale reliability in citizen science motivational research.
- Etter et al. (2023). Why do people participate in app-based environment-focused citizen science projects?
- Eveleigh et al. (2014). Designing for dabblers and deterring drop-outs in citizen science.
- Ganesh et al. (2026). Human well-being implications for participants involved in animal-related citizen science projects.
- Hall et al. (2024). How to close the loop with citizen scientists to advance meaningful science.
- Laptain, Pateman, Pocock y Archer (2026). How to evaluate participant demographics in citizen science. https://doi.org/10.5334/cstp.999
- Larson et al. (2020). The diverse motivations of citizen scientists.
- Levontin et al. (2022). Standardizing the assessment of citizen scientists' motivations.
- Lotfian, Ingensand y Brovelli (2021). The partnership of citizen science and machine learning.
- Lowe et al. (2025). Participation intensity influences motivations for contributing to iNaturalist.
- Pateman, Dyke y West (2021). The diversity of participants in environmental citizen science.
- Pelacho, Orejudo y Clemente-Gallardo (2025). Science as a commons: motivations for continued participation in citizen science projects.
- Peltoniemi et al. (2023). How citizen scientists learn.
- Phillips et al. (2018). A framework for articulating and measuring individual learning outcomes from participation in citizen science.
- Raddick et al. (2013). Galaxy Zoo: motivations of citizen scientists.
- Rotman et al. (2012, 2014). Dynamic changes in motivation; motivations affecting initial and long-term participation.
- Shirk et al. (2012). Public participation in scientific research: a framework for deliberate design.
