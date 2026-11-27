# Verificación documental de semanas 3 y 4

Fecha: 26 de noviembre de 2026. Autor de los entregables: David Juliam Cadena Barrera. Preparación y comprobación técnica: Codex.

| Entregable | Páginas PDF | Comprobación |
| --- | --- | --- |
| Requisitos de semana 3 | 7 | Ocho secciones, siete necesidades, nueve historias con dos criterios cada una y un caso de error, cinco RNF, cinco Must de nueve (55,56 %), trazabilidad y preguntas pendientes. |
| Bitácora de semana 3 | 4 | Cinco fichas completas de instrucciones de trabajo, tabla de defectos y reflexión de siete líneas. Se declara el papel de Codex y la ausencia de entrevista. |
| Diseño de semana 4 | 9 | Siete secciones, tres alternativas, matriz ponderada y sensibilidad, dos diagramas C4 con imagen y código completo, ADR, modelo y nueve operaciones API, cuatro fichas de IA. |

Los DOCX se generaron sobre copias de las plantillas suministradas. Se preservó el papel Carta, orientación vertical, márgenes de 0,9 pulgadas laterales y 0,8 pulgadas verticales, estilos y cabeceras verdes de tabla. El texto ampliado produce más páginas que los ejemplos vacíos. Los originales no se modificaron.

La comparación del paquete OOXML confirmó que requisitos y bitácora solo modifican `word/document.xml`. Diseño modifica ese contenido, las relaciones y los tipos de contenido para incorporar dos imágenes. Todas las partes restantes de los paquetes originales, incluidos estilos, tema, numeración, notas, comentarios y propiedades, se conservan byte a byte.

Se intentó `render_docx.py`; la herramienta falló porque no existe `soffice.exe` en este entorno Windows. La comprobación se completó mediante exportación de Microsoft Word a PDF en modo lectura y renderización de sus páginas con Poppler. Se inspeccionaron todas las páginas a 1500 píxeles de alto y se corrigieron los saltos que dejaban una fila o una parte del resumen aislada. No se observaron superposiciones, recortes, caracteres perdidos ni tablas fuera del área imprimible en la versión final.

La comprobación numérica detectó un error real del borrador del diseño: C se había redactado como 50, pero la suma ponderada es 51. Los pesos y puntajes se conservaron. [Registro del cálculo](verificacion_matriz.json), [reproducción del borrador](matriz_borrador_reproducido.txt) y [ejecución corregida](matriz_corregida_verificada.txt) conservan la evidencia; el script se ejecuta con `python docs/semana4/verificar_matriz.py` y pasa Ruff.

La verificación documental no sustituye la entrevista, el consentimiento ni la validación del cliente exigidos por la guía de semana 3. Esos pendientes están descritos en [estado de validación](../semana3/estado_validacion.md). Tampoco acredita por sí sola rendimiento con 1000 tickets ni una prueba de carga concurrente; los objetivos de dimensionamiento se mantienen diferenciados de resultados medidos.
