# Protocolo general de recolección y calidad IPW — v2.1

Fecha: 27 de octubre de 2026. Actualización documental autorizada: diseño para todos los comercios, categorías y subcategorías, con máxima cobertura observable de SKU. No hay autorización en esta actualización para ejecutar nuevas descargas, pruebas contra sitios o capturas programadas.

## 1. Vigencia y cambios frente al piloto

Este protocolo y `DISEÑO_BASE_IPW_v2_1.md` son la referencia documental general para próximas incorporaciones. El protocolo del piloto v1.0 y sus actas se preservan como antecedentes históricos. El núcleo de seis arroces continúa como conjunto de referencia y no limita el catálogo general.

Cambios expresos: recolectar normal y promocional publicados independientemente del origen del descuento; conservar categoría/subcategoría y unidades; incluir productos con condiciones o datos parciales sin descartarlos del catálogo; tratar precios al consumidor en Chile como finales con IVA; fechas de promoción solo si aparecen. Universalidad deja de ser un requisito de admisión a la base. La aceptación para un cálculo y la selección de la serie de precios permanecen separadas y pendientes de diseño para el alcance general.

## 2. Preparación de cada ejecución futura

Antes de una descarga, documentar alcance autorizado (comercios, canales, categorías y contextos), método, límites, momento y criterio de terminación. La dirección personal no es obligatoria. Registrar la ubicación y modalidad efectivamente conocidas; si no se muestran, usar no determinado y su motivo, sin bloquear el registro de productos/precios públicos. No exigir dirección ni inicio de sesión salvo que el comercio los requiera para mostrar precios. Para Lider la referencia actual es Peñalolén y despacho, según aclaración del usuario; no guardar la dirección exacta. En cada sesión registrar la evidencia disponible y sus límites, sin atribuir un contexto desconocido por herencia.

Priorizar cobertura de todos los SKU observables en el alcance autorizado. Documentar catálogo y jerarquía del comercio, paginación y variantes. No exigir mapeo INE previo para conservar un producto. Identificar códigos no publicados como faltantes, manteniendo identidad provisional trazable. Una ejecución parcial es válida como captura parcial, sin declararla cobertura total.

Respetar los controles de acceso y límites técnicos; ante control humano detener el acceso afectado y registrar incidencia. No evadirlo ni interpretar bloqueo como ausencia de catálogo. No realizar compras ni guardar direcciones privadas o credenciales. Esta versión no inicia sesiones ni autentica servicios.

## 3. Controles para la base

| Control | Regla de registro y calidad | Tratamiento del problema |
|---|---|---|
| Alcance y procedencia | Comercio, URL, fecha/hora y ejecución identificados; contexto conocido o marcado no determinado | Conservar bruto y revisar faltantes críticos; ubicación no determinada no excluye de la base, pero limita análisis geográficos |
| Identidad | Código fuente, SKU, Item y GTIN separados; atributos y versión trazables | Identidad provisional o revisión; no unir por precio/nombre solamente |
| Clasificación | Jerarquía original completa con padre y múltiples pertenencias | Categoría no determinada si falta; nunca fabricar subcategoría o código INE |
| Cantidad y presentación | Contenido, medida, tipo de unidad y pack separados | No comparar precios por medida hasta resolver ambigüedad |
| Normal/promocional/actual/anterior | Registrar etiqueta y valor monetario explícitos en campos distintos | Nulo si falta; “costaba” no pasa automáticamente a normal |
| Promociones condicionadas | Guardar precio monetario publicado y condiciones, cualquiera sea su origen | No excluir por tarjeta/club/cupón; no deducir precio por puntos, cashback o porcentaje |
| Fechas de promoción | Inicio y término solo si se publican; conservar precisión | Nulo con motivo si ausente o ambiguo; no inferir de la fecha de captura |
| Impuestos y moneda | Precio final con IVA para consumidores en Chile según criterio del proyecto; moneda explícita | Excepción o moneda dudosa: revisión; no recargo automático ni conversión silenciosa |
| Precio por medida | Guardar importe, denominador y precio al que corresponde; cálculo auxiliar separado | Marcar incoherencia sin sobrescribir la fuente |
| Disponibilidad | Guardar señal observada, agotado/no comprobado y momento | Ausencia de stock no elimina producto ni genera precio cero; esperar carga normal antes de concluir |
| Duplicados y ofertas múltiples | Identidad única; relaciones de categoría y promociones separadas | Conservar conflictos/eventos, sin doble conteo ni elección automática del menor |
| Evidencia | Referencia mínima verificable y versiones de extracción/reglas | Marcar evidencia parcial y sus límites; no afirmar ausencia de condiciones por fragmento incompleto |

Los faltantes se diferencian: no publicado, no leído, inaccesible, ambiguo o no aplicable. El valor nulo no significa precio cero, promoción inexistente o condición ausente. Datos de parseo inválidos se conservan en bruto y se ponen en revisión; no pasan como precios válidos. Mantener evidencia original y correcciones versionadas con motivo y responsable.

## 4. Cobertura, categorías y homologación

Al finalizar cada ejecución futura, informar productos únicos por comercio/vendedor/contexto, rutas cubiertas y pendientes, páginas leídas, incidencias y campos completos. Separar apariciones de SKU únicos y ofertas. Si se conoce un total publicado comparable, guardar su fecha, definición y diferencia; en caso contrario no inventar porcentaje de cobertura. El catálogo accesible depende del contexto y del momento.

Conservar clasificaciones nativas y una clasificación del estudio separada. Homologación INE con estado (pendiente, propuesta, validada o fuera de alcance), evidencia y versión. No atribuir al INE variedades no públicas. Un producto pendiente de homologación sigue en la base general.

“Más vendidos” es prioridad de recorrido/selección cuando esté declarado expresamente, sin usarlo como ponderador ni suponer ventas a partir de relevancia o patrocinio. La meta de cobertura no se limita a los primeros puestos.

## 5. Registro frente a cálculo

Estados separados: (a) registrado, (b) depurado con controles de campo, (c) homologado y (d) admitido a una serie/cálculo específico. La aceptación de un precio promocional condicionado para la base no determina su uso en el índice.

Antes de calcular por categoría/subcategoría, definir universo comparable, tratamiento de altas/bajas, precio seleccionado o escenarios normal/promocional, cambios de formato/calidad, frecuencia, regla temporal, faltantes, agregación y ponderación. No ponderar por número de capturas, categorías en las que aparece el SKU ni posición de ventas. Más cobertura puede mejorar información y también cambiar composición: no presentar una variación de surtido como inflación de un panel comparable.

Hasta aprobar esas reglas generales, no se asigna un `precio_indice` automático ni se recalculan series. Las reglas temporales conservadoras históricas del piloto no se extrapolan a todos los comercios por defecto. Ni precios anteriores publicados ni fechas inferidas crean historia. No se programa calendario con este protocolo.

## 6. Comprobación previa a futuras descargas

Con muestras locales y después con una prueba acotada expresamente autorizada, verificar: identidad y ceros iniciales; categorías múltiples sin doble conteo; normal/promocional/actual/anterior separados; ofertas condicionadas y simultáneas conservadas; packs y unidades; fechas ausentes o ambiguas; precio/kg de 800 g frente a precio/envase; agotados y carga incompleta; paginación y bloqueos; evidencia y timestamps. No se ejecutan esas pruebas contra sitios en esta actualización.

## 7. Compatibilidad histórica y entrega de esta versión

Los registros históricos de universalidad no se borran ni se convierten retroactivamente en comprobaciones positivas. Los pendientes anteriores de IVA se interpretan junto con el criterio posterior del usuario: precio final con IVA para el tratamiento del dato, sin afirmar comprobación transaccional. No se cambia catálogo, importes, estados históricos ni núcleo aprobado.

Se entregan diseño y protocolo generales versionados, sin nuevas descargas, modificaciones de módulos, migración de datos, instalación de herramientas ni programación. Las autorizaciones futuras deben indicar el alcance de ejecución; este diseño permite ampliar la base sin confundirlo con una ejecución ya autorizada.

## 8. Actualización v2.1: dirección y revisión geográfica histórica

Criterio autorizado por el usuario: prioridad a productos y precios, dirección no obligatoria y ubicación como atributo de contexto. No solicitar una dirección exacta para completar campos opcionales. Si el sitio exige localización para acceder a precios, registrar ese requisito y resolver el acceso dentro del alcance autorizado; no inventar un domicilio. Un control de acceso sigue siendo motivo de parada.

Para futuras series procurar contexto estable dentro de cada comercio cuando sea posible. Un cambio conocido de local, comuna o modalidad se marca como ruptura potencial de comparabilidad, sin tratarlo automáticamente como inflación. No se exige misma dirección entre comercios. La falta de ubicación puede excluir una observación de un análisis geográfico específico, pero no de la recolección general.

Lider: Peñalolén/despacho es la referencia actual declarada por el usuario para la dirección guardada; no prueba retrospectivamente el destino de todas las sesiones. Las observaciones históricas etiquetadas La Reina quedan en revisión geográfica pendiente. Conservar importes, fechas, IDs, etiquetas originales y evidencias; añadir la advertencia mediante una anotación separada, sin relocalizarlas masivamente a Peñalolén. No eliminar ni rechazar precios por esta revisión, ni dar por validada su comparabilidad temporal/geográfica.

Esta versión sustituye v2.0 en estas reglas; v2.0 y las actas del piloto se conservan como antecedentes. No inicia descargas ni programación.
