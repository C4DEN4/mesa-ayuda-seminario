# Revisión del informe de requisitos versión 1.3

Fecha: 27 de noviembre de 2026.

Se tomó como base la versión 1.2 editada por David Juliam Cadena Barrera. La copia
de origen se conserva sin modificar. La versión vigente se identifica en el
[índice de semana 3](README.md) y en el índice general de entrega.

## Cambios

- Cliente y datos: la propuesta S2 es la fuente documental y el Anexo A es un caso
  simulado. Se usa «entrevista con cliente o compañero exigida por la guía» y se
  mantiene P-01 pendiente, con duración mínima de 15 minutos.
- Anexo A: título «Caso de trabajo simulado derivado de la propuesta», aclaración
  del carácter ficticio y referencias A-01 a A-07 para preguntas y respuestas.
- Necesidades: encabezado «Cita simulada del Anexo A» y etiqueta explícita en cada
  una de las siete citas. Los fragmentos coinciden literalmente con las respuestas
  simuladas a las que remiten. Los tipos directa y derivada se refieren a S2, sin
  presentar la simulación como confirmación del cliente.
- Uso de IA, estado de validación y trazabilidad: explican la misma separación
  entre propuesta, simulación y entrevista pendiente.
- Fuente Markdown y enlaces de entrega: sincronizados con Word y PDF 1.3.

## Verificación

Se comprobaron las siete citas contra el Anexo A, la advertencia en introducción,
tabla y anexo, y la conservación de P-01. El paquete Word modifica únicamente
`word/document.xml` respecto de la fuente 1.2; sus otras 14 partes se preservan
byte a byte, incluidos estilos y configuración de página.

El renderizador empaquetado no pudo convertir Word porque falta LibreOffice en
este equipo. Se exportó con Microsoft Word a PDF y se renderizaron sus nueve
páginas con Poppler. Se inspeccionaron todas las páginas; no se observaron
recortes, superposiciones ni filas truncadas. Los saltos de página y la agrupación
de escenarios se ajustaron para conservar la lectura.

Los archivos sin sufijo de versión corresponden a la entrega anterior 1.0 y se
conservan como antecedente. La bitácora original del 26 de noviembre describe esa
elaboración histórica; este registro documenta el cambio posterior.

Esta revisión documental no constituye la entrevista ni la validación del cliente.
Los hashes y controles de la versión vigente están en [verificacion_v1.3.json](verificacion_v1.3.json).
