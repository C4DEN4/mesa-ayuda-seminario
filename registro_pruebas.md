# Registro de pruebas: tabla de casos y pruebas de la IA

Proyecto: Mesa de ayuda para gestionar incidentes técnicos  
Estudiante: David Juliam Cadena Barrera  
Fecha de preparación del entregable: 2026-11-29  
Actividad: Semana 7, suite generada con IA y registro de pruebas.

Esta actividad de pruebas se guarda separada del informe final integrador. El registro está en la raíz del repositorio, las pruebas nuevas en tests/semana7 y los soportes en docs/semana7_pruebas.

Alcance: 69 casos unitarios nuevos sobre tres funciones puras, además de las 64 pruebas históricas. La revisión y las ejecuciones fueron realizadas por Codex; la lectura, comprensión y aprobación del estudiante siguen siendo necesarias para la entrega. Las fechas UTC de las ejecuciones se conservan en sus archivos y no se cambian por la fecha de preparación de este documento.

Estado del oráculo: las historias y los contratos del prototipo son la referencia provisional. La entrevista real P-01 y la validación de límites y roles P-02/P-03 siguen pendientes. Ninguna regla se atribuye a un cliente entrevistado ni se deduce de ejecutar la implementación.

## 1. Tabla de casos

Las técnicas son particiones de equivalencia, análisis de valores límite y tablas de decisión. Cada fila corresponde a un caso recogido por pytest. Los IDs y los esperados completos están en [casos.json](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/docs/semana7_pruebas/casos.json).

Notación de datos fijos para evitar imprimir cadenas de 2000 caracteres en las tablas:

- A_base = "Bogotá: señal  ñ del equipo 'NUBE-731'" (dos espacios entre señal y ñ).
- D_base = "Caso ficticio S7-INC-731: la conexión de Bogotá falla en el equipo 'NUBE-ñ'."
- R_base = "Se restauró la señal  en Bogotá del equipo ficticio 'NUBE-ñ'; caso S7-INC-731."
- T(n): repetir "Bogotá, señal débil del equipo 'NUBE-ñ' S7-731; ", tomar los primeros n-1 caracteres y añadir ñ. Es un generador de datos fijo e independiente de producción; T(n) tiene n caracteres y conserva ñ al final. La aceptación de cada longitud está escrita explícitamente en la parametrización.
- V = dato válido; I = dato inválido. Los espacios, tabulaciones y saltos de línea exteriores se eliminan; se conservan los interiores.
- Cada ID remite al nombre de función y nodeid completo de pytest en casos.json y revision_casos.csv.

### Regla R1: validar_incidente, contrato de registro HU-01

**Regla completa (el oráculo):** asunto y descripción son cadenas; después de recortar blancos exteriores, el asunto admite de 3 a 120 caracteres y la descripción de 10 a 2000, incluyendo ambos extremos. La prioridad omitida es media. Si se aporta debe ser una cadena exactamente igual a baja, media, alta o critica. Se devuelve un diccionario nuevo e igual a los tres valores normalizados esperados. Cualquier incumplimiento lanza ValueError. Para que se acepte deben cumplirse conjuntamente las tres condiciones.

Fuente: HU-01-CA1/CA2 y contrato de la funcionalidad S5 del README; reglas derivadas del prototipo identificadas en requisitos v1.3. La tabla se diseñó con estos contratos antes de ejecutar la nueva suite.

**Ambigüedades encontradas:** la propuesta inicial no fija longitudes ni catálogo. Se usan provisionalmente los valores documentados, sin acreditar validación del cliente. Se interpreta el catálogo literalmente: Alta, crítica y " alta " no son el valor alta/critica. No se introduce conversión automática de prioridad. Este criterio está pendiente de validación en P-03.

| Técnica | Partición o límite | Entrada | Esperado | Prueba / ID |
| --- | --- | --- | --- | --- |
| particiones de equivalencia | Textos válidos con blancos exteriores; prioridad omitida. | asunto=" \tBogotá: señal  ñ del equipo 'NUBE-731'\n"; descripcion="\nCaso ficticio S7-INC-731: la conexión de Bogotá falla en el equipo 'NUBE-ñ'.\t "; sin prioridad. | dict exacto: asunto=A_base, descripcion=D_base, prioridad='media'. | S7-R1-NORMALIZA |
| analisis de valores limite | Asunto con 2 caracteres después de strip; intervalo [3, 120]. | Asunto sintético T(2) rodeado por un espacio; descripción sintética válida; prioridad alta. T repite la semilla de conftest y termina en ñ. | Lanza excepción de tipo exacto ValueError. | S7-R1-ASUNTO-002 |
| analisis de valores limite | Asunto con 3 caracteres después de strip; intervalo [3, 120]. | Asunto sintético T(3) rodeado por un espacio; descripción sintética válida; prioridad alta. T repite la semilla de conftest y termina en ñ. | dict exacto: asunto=T(3), descripcion=D_base, prioridad='alta'. | S7-R1-ASUNTO-003 |
| analisis de valores limite | Asunto con 4 caracteres después de strip; intervalo [3, 120]. | Asunto sintético T(4) rodeado por un espacio; descripción sintética válida; prioridad alta. T repite la semilla de conftest y termina en ñ. | dict exacto: asunto=T(4), descripcion=D_base, prioridad='alta'. | S7-R1-ASUNTO-004 |
| analisis de valores limite | Asunto con 119 caracteres después de strip; intervalo [3, 120]. | Asunto sintético T(119) rodeado por un espacio; descripción sintética válida; prioridad alta. T repite la semilla de conftest y termina en ñ. | dict exacto: asunto=T(119), descripcion=D_base, prioridad='alta'. | S7-R1-ASUNTO-119 |
| analisis de valores limite | Asunto con 120 caracteres después de strip; intervalo [3, 120]. | Asunto sintético T(120) rodeado por un espacio; descripción sintética válida; prioridad alta. T repite la semilla de conftest y termina en ñ. | dict exacto: asunto=T(120), descripcion=D_base, prioridad='alta'. | S7-R1-ASUNTO-120 |
| analisis de valores limite | Asunto con 121 caracteres después de strip; intervalo [3, 120]. | Asunto sintético T(121) rodeado por un espacio; descripción sintética válida; prioridad alta. T repite la semilla de conftest y termina en ñ. | Lanza excepción de tipo exacto ValueError. | S7-R1-ASUNTO-121 |
| analisis de valores limite | Descripción con 9 caracteres después de strip; intervalo [10, 2000]. | Asunto sintético válido; descripción sintética T(9) rodeada por tabulador y salto de línea; prioridad baja. T se define en conftest. | Lanza excepción de tipo exacto ValueError. | S7-R1-DESCRIPCION-0009 |
| analisis de valores limite | Descripción con 10 caracteres después de strip; intervalo [10, 2000]. | Asunto sintético válido; descripción sintética T(10) rodeada por tabulador y salto de línea; prioridad baja. T se define en conftest. | dict exacto: asunto=A_base, descripcion=T(10), prioridad='baja'. | S7-R1-DESCRIPCION-0010 |
| analisis de valores limite | Descripción con 11 caracteres después de strip; intervalo [10, 2000]. | Asunto sintético válido; descripción sintética T(11) rodeada por tabulador y salto de línea; prioridad baja. T se define en conftest. | dict exacto: asunto=A_base, descripcion=T(11), prioridad='baja'. | S7-R1-DESCRIPCION-0011 |
| analisis de valores limite | Descripción con 1999 caracteres después de strip; intervalo [10, 2000]. | Asunto sintético válido; descripción sintética T(1999) rodeada por tabulador y salto de línea; prioridad baja. T se define en conftest. | dict exacto: asunto=A_base, descripcion=T(1999), prioridad='baja'. | S7-R1-DESCRIPCION-1999 |
| analisis de valores limite | Descripción con 2000 caracteres después de strip; intervalo [10, 2000]. | Asunto sintético válido; descripción sintética T(2000) rodeada por tabulador y salto de línea; prioridad baja. T se define en conftest. | dict exacto: asunto=A_base, descripcion=T(2000), prioridad='baja'. | S7-R1-DESCRIPCION-2000 |
| analisis de valores limite | Descripción con 2001 caracteres después de strip; intervalo [10, 2000]. | Asunto sintético válido; descripción sintética T(2001) rodeada por tabulador y salto de línea; prioridad baja. T se define en conftest. | Lanza excepción de tipo exacto ValueError. | S7-R1-DESCRIPCION-2001 |
| particiones de equivalencia | Valor válido del catálogo: baja. | Asunto y descripción sintéticos válidos; prioridad='baja'. | dict exacto: asunto=A_base, descripcion=D_base, prioridad='baja'. | S7-R1-PRIORIDAD-BAJA |
| particiones de equivalencia | Valor válido del catálogo: media. | Asunto y descripción sintéticos válidos; prioridad='media'. | dict exacto: asunto=A_base, descripcion=D_base, prioridad='media'. | S7-R1-PRIORIDAD-MEDIA |
| particiones de equivalencia | Valor válido del catálogo: alta. | Asunto y descripción sintéticos válidos; prioridad='alta'. | dict exacto: asunto=A_base, descripcion=D_base, prioridad='alta'. | S7-R1-PRIORIDAD-ALTA |
| particiones de equivalencia | Valor válido del catálogo: critica. | Asunto y descripción sintéticos válidos; prioridad='critica'. | dict exacto: asunto=A_base, descripcion=D_base, prioridad='critica'. | S7-R1-PRIORIDAD-CRITICA |
| particiones de equivalencia | Cadena fuera del catálogo | Asunto y descripción sintéticos válidos; prioridad='urgente'. | Lanza excepción de tipo exacto ValueError. | S7-R1-PRIORIDAD-AJENA |
| particiones de equivalencia | Capitalización fuera del catálogo | Asunto y descripción sintéticos válidos; prioridad='Alta'. | Lanza excepción de tipo exacto ValueError. | S7-R1-PRIORIDAD-MAYUSCULA |
| particiones de equivalencia | Valor acentuado fuera del catálogo | Asunto y descripción sintéticos válidos; prioridad='crítica'. | Lanza excepción de tipo exacto ValueError. | S7-R1-PRIORIDAD-TILDE |
| particiones de equivalencia | Prioridad con espacios: sin normalización autorizada | Asunto y descripción sintéticos válidos; prioridad=' alta '. | Lanza excepción de tipo exacto ValueError. | S7-R1-PRIORIDAD-ESPACIOS |
| particiones de equivalencia | Cadena vacía | Asunto y descripción sintéticos válidos; prioridad=''. | Lanza excepción de tipo exacto ValueError. | S7-R1-PRIORIDAD-VACIA |
| particiones de equivalencia | Cadena de espacios, tabulador y salto de línea | Asunto y descripción sintéticos válidos; prioridad=' \t\n'. | Lanza excepción de tipo exacto ValueError. | S7-R1-PRIORIDAD-BLANCOS |
| particiones de equivalencia | asunto: tipo NoneType, diferente de str. | Base: asunto y descripción sintéticos válidos, prioridad critica. Se reemplaza únicamente asunto=None. | Lanza excepción de tipo exacto ValueError. | S7-R1-ASUNTO-NONE |
| particiones de equivalencia | asunto: tipo int, diferente de str. | Base: asunto y descripción sintéticos válidos, prioridad critica. Se reemplaza únicamente asunto=731. | Lanza excepción de tipo exacto ValueError. | S7-R1-ASUNTO-NUMERO |
| particiones de equivalencia | asunto: tipo bool, diferente de str. | Base: asunto y descripción sintéticos válidos, prioridad critica. Se reemplaza únicamente asunto=True. | Lanza excepción de tipo exacto ValueError. | S7-R1-ASUNTO-BOOL |
| particiones de equivalencia | asunto: tipo list, diferente de str. | Base: asunto y descripción sintéticos válidos, prioridad critica. Se reemplaza únicamente asunto=['ñ']. | Lanza excepción de tipo exacto ValueError. | S7-R1-ASUNTO-LISTA |
| particiones de equivalencia | descripcion: tipo NoneType, diferente de str. | Base: asunto y descripción sintéticos válidos, prioridad critica. Se reemplaza únicamente descripcion=None. | Lanza excepción de tipo exacto ValueError. | S7-R1-DESCRIPCION-NONE |
| particiones de equivalencia | descripcion: tipo int, diferente de str. | Base: asunto y descripción sintéticos válidos, prioridad critica. Se reemplaza únicamente descripcion=731. | Lanza excepción de tipo exacto ValueError. | S7-R1-DESCRIPCION-NUMERO |
| particiones de equivalencia | descripcion: tipo bool, diferente de str. | Base: asunto y descripción sintéticos válidos, prioridad critica. Se reemplaza únicamente descripcion=False. | Lanza excepción de tipo exacto ValueError. | S7-R1-DESCRIPCION-BOOL |
| particiones de equivalencia | descripcion: tipo list, diferente de str. | Base: asunto y descripción sintéticos válidos, prioridad critica. Se reemplaza únicamente descripcion=['ñ']. | Lanza excepción de tipo exacto ValueError. | S7-R1-DESCRIPCION-LISTA |
| particiones de equivalencia | prioridad: tipo NoneType, diferente de str. | Base: asunto y descripción sintéticos válidos, prioridad critica. Se reemplaza únicamente prioridad=None. | Lanza excepción de tipo exacto ValueError. | S7-R1-PRIORIDAD-NONE |
| particiones de equivalencia | prioridad: tipo int, diferente de str. | Base: asunto y descripción sintéticos válidos, prioridad critica. Se reemplaza únicamente prioridad=731. | Lanza excepción de tipo exacto ValueError. | S7-R1-PRIORIDAD-NUMERO |
| particiones de equivalencia | prioridad: tipo bool, diferente de str. | Base: asunto y descripción sintéticos válidos, prioridad critica. Se reemplaza únicamente prioridad=True. | Lanza excepción de tipo exacto ValueError. | S7-R1-PRIORIDAD-BOOL |
| particiones de equivalencia | prioridad: tipo list, diferente de str. | Base: asunto y descripción sintéticos válidos, prioridad critica. Se reemplaza únicamente prioridad=['alta']. | Lanza excepción de tipo exacto ValueError. | S7-R1-PRIORIDAD-LISTA |
| particiones de equivalencia | asunto: cero caracteres después de strip. | asunto=''; restantes campos sintéticos válidos, prioridad alta. | Lanza excepción de tipo exacto ValueError. | S7-R1-ASUNTO-VACIO |
| particiones de equivalencia | asunto: cero caracteres después de strip. | asunto=' \t\n'; restantes campos sintéticos válidos, prioridad alta. | Lanza excepción de tipo exacto ValueError. | S7-R1-ASUNTO-BLANCOS |
| particiones de equivalencia | descripcion: cero caracteres después de strip. | descripcion=''; restantes campos sintéticos válidos, prioridad alta. | Lanza excepción de tipo exacto ValueError. | S7-R1-DESCRIPCION-VACIA |
| particiones de equivalencia | descripcion: cero caracteres después de strip. | descripcion=' \t\n'; restantes campos sintéticos válidos, prioridad alta. | Lanza excepción de tipo exacto ValueError. | S7-R1-DESCRIPCION-BLANCOS |
| tabla de decision | Validez asunto/descripción/prioridad: VVV; V=válido, I=inválido. | asunto="Bogotá: señal  ñ del equipo 'NUBE-731'"; descripcion="Caso ficticio S7-INC-731: la conexión de Bogotá falla en el equipo 'NUBE-ñ'."; prioridad='critica'. | dict exacto: asunto=A_base, descripcion=D_base, prioridad='critica'. | S7-R1-DECISION-VVV |
| tabla de decision | Validez asunto/descripción/prioridad: VVI; V=válido, I=inválido. | asunto="Bogotá: señal  ñ del equipo 'NUBE-731'"; descripcion="Caso ficticio S7-INC-731: la conexión de Bogotá falla en el equipo 'NUBE-ñ'."; prioridad='sin_catalogo'. | Lanza excepción de tipo exacto ValueError. | S7-R1-DECISION-VVI |
| tabla de decision | Validez asunto/descripción/prioridad: VIV; V=válido, I=inválido. | asunto="Bogotá: señal  ñ del equipo 'NUBE-731'"; descripcion='corto ñ'; prioridad='critica'. | Lanza excepción de tipo exacto ValueError. | S7-R1-DECISION-VIV |
| tabla de decision | Validez asunto/descripción/prioridad: VII; V=válido, I=inválido. | asunto="Bogotá: señal  ñ del equipo 'NUBE-731'"; descripcion='corto ñ'; prioridad='sin_catalogo'. | Lanza excepción de tipo exacto ValueError. | S7-R1-DECISION-VII |
| tabla de decision | Validez asunto/descripción/prioridad: IVV; V=válido, I=inválido. | asunto='ñ'; descripcion="Caso ficticio S7-INC-731: la conexión de Bogotá falla en el equipo 'NUBE-ñ'."; prioridad='critica'. | Lanza excepción de tipo exacto ValueError. | S7-R1-DECISION-IVV |
| tabla de decision | Validez asunto/descripción/prioridad: IVI; V=válido, I=inválido. | asunto='ñ'; descripcion="Caso ficticio S7-INC-731: la conexión de Bogotá falla en el equipo 'NUBE-ñ'."; prioridad='sin_catalogo'. | Lanza excepción de tipo exacto ValueError. | S7-R1-DECISION-IVI |
| tabla de decision | Validez asunto/descripción/prioridad: IIV; V=válido, I=inválido. | asunto='ñ'; descripcion='corto ñ'; prioridad='critica'. | Lanza excepción de tipo exacto ValueError. | S7-R1-DECISION-IIV |
| tabla de decision | Validez asunto/descripción/prioridad: III; V=válido, I=inválido. | asunto='ñ'; descripcion='corto ñ'; prioridad='sin_catalogo'. | Lanza excepción de tipo exacto ValueError. | S7-R1-DECISION-III |

#### Tabla de decisión R1: las tres condiciones deben cumplirse

| Asunto válido | Descripción válida | Prioridad válida | Esperado | Prueba / ID |
| --- | --- | --- | --- | --- |
| V | V | V | Diccionario exacto A_base/D_base/critica | S7-R1-DECISION-VVV |
| V | V | I | ValueError exacto | S7-R1-DECISION-VVI |
| V | I | V | ValueError exacto | S7-R1-DECISION-VIV |
| V | I | I | ValueError exacto | S7-R1-DECISION-VII |
| I | V | V | ValueError exacto | S7-R1-DECISION-IVV |
| I | V | I | ValueError exacto | S7-R1-DECISION-IVI |
| I | I | V | ValueError exacto | S7-R1-DECISION-IIV |
| I | I | I | ValueError exacto | S7-R1-DECISION-III |

### Regla R2: _texto aplicado a la resolución HU-05

**Regla completa (el oráculo):** la resolución es texto, se recortan únicamente sus blancos exteriores y debe tener de 10 a 2000 caracteres después del recorte, inclusive. Devuelve exactamente el texto normalizado; una longitud fuera del intervalo o un tipo no textual lanza ValueError. Se invoca _texto(valor, "La resolución", 10, 2000).

Fuente: HU-05, criterio de resolución suficiente y reglas de ejecución del README. Se prueba la función pura de validación del texto; los estados y la asignación del ticket pertenecen a otras pruebas históricas.

**Ambigüedades encontradas:** el límite superior de resolución es una decisión documentada del prototipo, pendiente P-03. No se exige eliminar blancos interiores ni transformar tildes. Los parámetros mínimo/máximo de esta actividad se fijan en 10/2000; no se inventa una regla para intervalos arbitrarios.

| Técnica | Partición o límite | Entrada | Esperado | Prueba / ID |
| --- | --- | --- | --- | --- |
| analisis de valores limite | Resolución con 9 caracteres después de strip; intervalo [10, 2000]. | Texto sintético T(9) rodeado por tabulador y salto de línea; campo='La resolución', minimo=10, maximo=2000. T se define en conftest. | Lanza excepción de tipo exacto ValueError. | S7-R2-RESOLUCION-0009 |
| analisis de valores limite | Resolución con 10 caracteres después de strip; intervalo [10, 2000]. | Texto sintético T(10) rodeado por tabulador y salto de línea; campo='La resolución', minimo=10, maximo=2000. T se define en conftest. | Texto T(10) exacto. | S7-R2-RESOLUCION-0010 |
| analisis de valores limite | Resolución con 11 caracteres después de strip; intervalo [10, 2000]. | Texto sintético T(11) rodeado por tabulador y salto de línea; campo='La resolución', minimo=10, maximo=2000. T se define en conftest. | Texto T(11) exacto. | S7-R2-RESOLUCION-0011 |
| analisis de valores limite | Resolución con 1999 caracteres después de strip; intervalo [10, 2000]. | Texto sintético T(1999) rodeado por tabulador y salto de línea; campo='La resolución', minimo=10, maximo=2000. T se define en conftest. | Texto T(1999) exacto. | S7-R2-RESOLUCION-1999 |
| analisis de valores limite | Resolución con 2000 caracteres después de strip; intervalo [10, 2000]. | Texto sintético T(2000) rodeado por tabulador y salto de línea; campo='La resolución', minimo=10, maximo=2000. T se define en conftest. | Texto T(2000) exacto. | S7-R2-RESOLUCION-2000 |
| analisis de valores limite | Resolución con 2001 caracteres después de strip; intervalo [10, 2000]. | Texto sintético T(2001) rodeado por tabulador y salto de línea; campo='La resolución', minimo=10, maximo=2000. T se define en conftest. | Lanza excepción de tipo exacto ValueError. | S7-R2-RESOLUCION-2001 |
| particiones de equivalencia | Resolución válida con blancos exteriores y dos espacios interiores. | Texto=" \t\nSe restauró la señal  en Bogotá del equipo ficticio 'NUBE-ñ'; caso S7-INC-731.\r\n "; campo="La resolución"; límites 10 y 2000. | Texto R_base exacto, sin los blancos exteriores añadidos. | S7-R2-NORMALIZA |
| particiones de equivalencia | Tipo diferente de str. | valor=None; campo='La resolución'; minimo=10; maximo=2000. | Lanza excepción de tipo exacto ValueError. | S7-R2-RESOLUCION-NONE |
| particiones de equivalencia | Tipo diferente de str. | valor=731; campo='La resolución'; minimo=10; maximo=2000. | Lanza excepción de tipo exacto ValueError. | S7-R2-RESOLUCION-NUMERO |
| particiones de equivalencia | Tipo diferente de str. | valor=True; campo='La resolución'; minimo=10; maximo=2000. | Lanza excepción de tipo exacto ValueError. | S7-R2-RESOLUCION-BOOL |
| particiones de equivalencia | Tipo diferente de str. | valor=['señal']; campo='La resolución'; minimo=10; maximo=2000. | Lanza excepción de tipo exacto ValueError. | S7-R2-RESOLUCION-LISTA |
| particiones de equivalencia | Cero caracteres después de strip. | valor=''; campo='La resolución'; minimo=10; maximo=2000. | Lanza excepción de tipo exacto ValueError. | S7-R2-RESOLUCION-VACIA |
| particiones de equivalencia | Cero caracteres después de strip. | valor=' \t\n'; campo='La resolución'; minimo=10; maximo=2000. | Lanza excepción de tipo exacto ValueError. | S7-R2-RESOLUCION-BLANCOS |

### Regla R3: require_role, autorización por rol

**Regla completa (el oráculo):** con un actor identificado por el servidor y una lista de roles permitidos, la función retorna None si su rol pertenece a esa lista; en otro caso lanza exactamente DomainError con status 403. Para cambiar prioridad solo se permite coordinador (HU-03). Como comprobación genérica de la lista de dos roles, se permite tecnico/coordinador y se deniega solicitante. Una lista sin roles autorizados deniega a los tres roles.

Fuente: HU-03-CA2 y RNF-01, junto con el contrato del guardián de roles. Esta función solo comprueba el rol; no acredita asignación, propiedad ni transición de estado.

**Ambigüedades encontradas:** los roles del prototipo siguen sujetos a P-02. Para esta función los límites numéricos no aplican: las particiones son categorías (pertenece/no pertenece/lista vacía). No se crean usuarios reales con roles ajenos al catálogo.

| Técnica | Partición o límite | Entrada | Esperado | Prueba / ID |
| --- | --- | --- | --- | --- |
| tabla de decision | cambiar prioridad; rol=solicitante; roles autorizados=('coordinador',). | Actor ficticio de conftest con role='solicitante'; require_role(actor, *('coordinador',)). | Lanza excepción de tipo exacto DomainError con status == 403. | S7-R3-PRI-SOLICITANTE |
| tabla de decision | cambiar prioridad; rol=tecnico; roles autorizados=('coordinador',). | Actor ficticio de conftest con role='tecnico'; require_role(actor, *('coordinador',)). | Lanza excepción de tipo exacto DomainError con status == 403. | S7-R3-PRI-TECNICO |
| tabla de decision | cambiar prioridad; rol=coordinador; roles autorizados=('coordinador',). | Actor ficticio de conftest con role='coordinador'; require_role(actor, *('coordinador',)). | Retorna exactamente None. | S7-R3-PRI-COORDINADOR |
| tabla de decision | atender por pertenencia a roles; rol=solicitante; roles autorizados=('tecnico', 'coordinador'). | Actor ficticio de conftest con role='solicitante'; require_role(actor, *('tecnico', 'coordinador')). | Lanza excepción de tipo exacto DomainError con status == 403. | S7-R3-ATE-SOLICITANTE |
| tabla de decision | atender por pertenencia a roles; rol=tecnico; roles autorizados=('tecnico', 'coordinador'). | Actor ficticio de conftest con role='tecnico'; require_role(actor, *('tecnico', 'coordinador')). | Retorna exactamente None. | S7-R3-ATE-TECNICO |
| tabla de decision | atender por pertenencia a roles; rol=coordinador; roles autorizados=('tecnico', 'coordinador'). | Actor ficticio de conftest con role='coordinador'; require_role(actor, *('tecnico', 'coordinador')). | Retorna exactamente None. | S7-R3-ATE-COORDINADOR |
| tabla de decision | lista de autorizaciones vacía; rol=solicitante; roles autorizados=(). | Actor ficticio de conftest con role='solicitante'; require_role(actor, *()). | Lanza excepción de tipo exacto DomainError con status == 403. | S7-R3-SIN-ROLES-SOLICITANTE |
| tabla de decision | lista de autorizaciones vacía; rol=tecnico; roles autorizados=(). | Actor ficticio de conftest con role='tecnico'; require_role(actor, *()). | Lanza excepción de tipo exacto DomainError con status == 403. | S7-R3-SIN-ROLES-TECNICO |
| tabla de decision | lista de autorizaciones vacía; rol=coordinador; roles autorizados=(). | Actor ficticio de conftest con role='coordinador'; require_role(actor, *()). | Lanza excepción de tipo exacto DomainError con status == 403. | S7-R3-SIN-ROLES-COORDINADOR |

## 2. Pruebas de la IA descartadas o corregidas

**Prompt usado:** se pidió a un agente una propuesta inicial de nueve pruebas (tres por función), entregándole las reglas y las rutas de importación, sin permitirle leer la implementación ni la suite histórica. Otro encargo diseñó los casos formales y la suite final a partir de las mismas reglas. El agente principal contrastó el borrador con el contrato, la tabla y los tests históricos. No se presenta esta revisión automatizada como una revisión humana del estudiante.

El [borrador inicial](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/docs/semana7_pruebas/propuesta_ia_inicial.py.txt) se conserva sin alterar. Enlace a la bitácora: entradas 15, 16 y 17 de la sección Semana 7. La revisión no encontró un esperado falso que hubiera que acomodar al código: corrigió cobertura y trazabilidad y descartó redundancia. No se fabrican errores de la IA para completar la tabla.

| Id / prueba generada | Decisión | Por qué | En su lugar |
| --- | --- | --- | --- |
| P-01 test_validar_incidente_normaliza_y_aplica_prioridad_media | Descartada | Repite las particiones normales de los dos casos históricos de prioridad predeterminada y recorte. No aporta un borde ni una regla distinta. | Se conservan los tests históricos; S7-R1-NORMALIZA añade Unicode, apóstrofo y preservación de espacios interiores. |
| P-02 test_validar_incidente_acepta_limites_y_prioridades | Corregida | Mezcla los límites de dos campos y el catálogo; faltan los vecinos interiores y no hay comentario por fila. | Separación en límites de asunto y descripción (6 cada uno) y catálogo completo (4); IDs y comentarios por fila. |
| P-03 test_validar_incidente_rechaza_datos_invalidos | Corregida | Borrador parcial: faltan variantes de tipo y las ocho combinaciones de condiciones. La causa de cada fila no estaba comentada. | Casos R1 de tipos, vacíos, prioridades inválidas y tabla de decisión VVV a III; error exacto ValueError. |
| P-04 test_texto_normaliza_y_acepta_minimo_de_resolucion | Conservada | El mínimo inclusivo y el recorte salen de la regla de resolución; la igualdad verifica el texto esperado. | S7-R2-RESOLUCION-0010 y S7-R2-NORMALIZA, con fixture local sintético. |
| P-05 test_texto_acepta_maximo_de_resolucion | Conservada | Verifica la aceptación del máximo exacto de 2000 y el texto completo. | S7-R2-RESOLUCION-2000; se añaden por separado sus vecinos 1999 y 2001. |
| P-06 test_texto_rechaza_resoluciones_invalidas | Corregida | Faltan booleano y lista como tipos inválidos, comentarios e identificadores de partición. | R2 resoluciones inválidas y límites por separado, con pytest.raises(ValueError) y comprobación del tipo exacto. |
| P-07 test_require_role_permite_coordinador_para_cambiar_prioridad | Conservada | El rol autorizado procede de HU-03; el contrato del guardián retorna None si permite continuar. | S7-R3-PRI-COORDINADOR junto con los dos roles denegados para que devolver siempre None no pase la suite. |
| P-08 test_require_role_rechaza_otros_roles_para_cambiar_prioridad | Corregida | Mezcla roles existentes con valores que no son roles del sistema. Esas filas no acreditan usuarios autenticados reales de esos roles. | Se prueban los tres roles del catálogo en prioridad, atención y lista vacía; tipo exacto DomainError y status=403. |
| P-09 test_require_role_admite_un_rol_entre_varios_autorizados | Conservada | Cubre pertenencia a una lista con dos roles. Es un control de rol, no una comprobación de propiedad o asignación del ticket. | S7-R3-ATE-TECNICO, S7-R3-ATE-COORDINADOR y S7-R3-ATE-SOLICITANTE. |

Resultado de la revisión del borrador: 4 propuestas conservadas, 4 corregidas y 1 descartada. Las propuestas conservadas se integran en casos parametrizados, no como nueve funciones duplicadas.

Cada uno de los 69 casos finales se revisó contra la regla: origen del esperado, sensibilidad de la aserción y partición diferenciada. revision_casos.csv permite localizarlo. Solo las tres mutaciones de la sección 3 tienen demostración dinámica de sensibilidad; no se afirma un análisis exhaustivo de todas las mutaciones posibles. Los casos finales se ejecutaron y aprobaron; los esperados no se cambiaron para conseguir ese resultado.

## 3. Romper el código a propósito

Se creó un repositorio Git temporal con copia del código y las pruebas, sin copiar instance ni contraseñas locales. Se ejecutó una base de 69 casos aprobados. Después se introdujo un solo cambio por vez, se ejecutaron las pruebas y se restauró el archivo mediante git restore --source=HEAD -- archivo. Antes de pasar al siguiente cambio se comparó el SHA-256. Nunca se ejecutó git restore sobre la carpeta de trabajo del usuario.

| Cambio introducido | Archivo y línea | ¿Alguna prueba falló? | Qué hice |
| --- | --- | --- | --- |
| M-01: Excluir indebidamente el límite mínimo; if not minimo <= len(valor) <= maximo: -> if not minimo < len(valor) <= maximo: | mesa_ayuda/domain.py:12 | Sí, 3 casos. Ejemplo: test_r1_limites_asunto[S7-R1-ASUNTO-003] | git restore --source=HEAD -- mesa_ayuda/domain.py. Hash idéntico antes/después; nueva base de 69 aprobadas al terminar. |
| M-02: Aceptar prioridades de texto fuera del catálogo; if not isinstance(prioridad, str) or prioridad not in PRIORIDADES: -> if not isinstance(prioridad, str): | mesa_ayuda/domain.py:21 | Sí, 7 casos. Ejemplo: test_r1_prioridades_invalidas[S7-R1-PRIORIDAD-AJENA] | git restore --source=HEAD -- mesa_ayuda/domain.py. Hash idéntico antes/después; nueva base de 69 aprobadas al terminar. |
| M-03: Omitir la comprobación de permisos y permitir cualquier rol; if actor["role"] not in roles: -> if False: | mesa_ayuda/service.py:17 | Sí, 6 casos. Ejemplo: test_r3_roles_para_cambiar_prioridad[S7-R3-PRI-SOLICITANTE] | git restore --source=HEAD -- mesa_ayuda/service.py. Hash idéntico antes/después; nueva base de 69 aprobadas al terminar. |

Los tres errores fueron detectados por pruebas fallidas. M-01 produjo ValueError inesperado en entradas válidas; M-02 y M-03 hicieron fallar la expectativa de una excepción. No hubo un mutante superviviente que exigiera agregar otro caso. El resultado restaurado fue correcto, el snapshot quedó limpio y el código original conservó sus hashes. Estos son errores deliberados del ejercicio; se distinguen de los cuatro fallos reales encontrados durante la semana 6.

Evidencia: mutaciones.json, M-01_fallo.txt, M-02_fallo.txt, M-03_fallo.txt, sus XML y 03_mutaciones_restaurado.txt en docs/semana7_pruebas/evidencias. Script reproducible: scripts/verificar_mutaciones_s7.py.

## 4. Datos de prueba

**Origen:** datos sintéticos generados con apoyo de IA en la fixture datos_sinteticos de tests/semana7/conftest.py. Sus alias, identificadores, equipos y casos son inventados y no representan personas ni organizaciones reales. Bogotá se usa solo como contexto geográfico. Confirmación técnica: no se incorporaron datos de personas reales ni las cuentas locales de demostración.

**Casos difíciles incluidos:** tildes, ñ, apóstrofo, espacios exteriores e interiores, tabulación, salto de línea, cadena vacía, None, enteros y booleanos. Las pruebas de longitud alcanzan 2001 caracteres. Los datos no incluyen teléfonos ni correos porque estas funciones no los reciben; no se inventan campos fuera del alcance.

Los esperados se fijan mediante valores del fixture independiente y constantes de la tabla; no se calculan invocando la función que se prueba. No hay cálculos decimales ni dinero en las reglas seleccionadas: pytest.approx no aplica.

## 5. Ejecución y reproducibilidad

- Casos nuevos: 69 (R1: 47, R2: 13, R3: 9), todos unitarios, sin crear aplicación ni base de datos.
- Suite completa: 133 aprobados (64 históricos + 69 nuevos), en 34,81 s en esta ejecución local.
- Cobertura de líneas: 82 %. Aumentar los casos no implica aumentar ese porcentaje; los nuevos casos profundizan las particiones y decisiones.
- Linter Ruff: sin avisos.
- Mutaciones detectadas: 3 de las 3 introducidas; 3, 7 y 6 casos fallidos respectivamente.
- El CLI conserva cobertura unitaria 0 %; los comandos básicos tienen comprobaciones históricas de instalación.

Desde la raíz del repositorio, usando su entorno Python:

```powershell
python -m pytest tests/semana7 -v
python -m pytest -v --cov=mesa_ayuda --cov-report=term-missing
python -m ruff check .
python scripts/verificar_mutaciones_s7.py
```

En la instalación actual de este equipo se puede sustituir python por ..\.venv\Scripts\python.exe. En una clonación nueva siga la instalación del README. Los logs y XML están en docs/semana7_pruebas/evidencias.

## 6. Estado académico y entrega

Se completó la actividad técnica con reglas, tablas, suite, revisión del borrador, mutaciones y datos sintéticos. La entrevista y la aceptación de reglas por cliente/docente continúan pendientes P-01/P-02/P-03; el registro no acredita esa validación ni una revisión manual del estudiante. Antes de presentar, el estudiante debe poder justificar los esperados y explicar los casos.

Fuentes de oráculos: docs/semana3/requisitos.md (HU-01, HU-03, HU-05, RNF-01) y contrato S5 del README. Guía académica: Tarea_Semana_7.pdf, páginas 1-3, y plantilla registro_pruebas.md suministradas por el estudiante.

Repositorio: https://github.com/C4DEN4/mesa-ayuda-seminario
