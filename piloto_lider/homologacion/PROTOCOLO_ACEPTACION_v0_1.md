# Protocolo de homologación y aceptación — propuesta v0.1

Fecha: 20 de octubre de 2026. Estado: para revisión del usuario, no aprobado.
Actualización del 20 de octubre de 2026: el usuario autorizó incorporar la
prioridad de selección por Más vendidos descrita en 4.1. Esa autorización no
aprueba el resto del protocolo ni acredita el orden de los diez productos.
Alcance: RP001–RP010, arroz de Lider, despacho en La Reina. Esta etapa se realizó
exclusivamente con archivos locales; no hubo nuevas consultas a Lider. Tampoco
se ejecuta aquí un motor de índices ni se autorizan capturas posteriores.

## 1. Referencia y límites de la homologación

La canasta local base 2023 identifica el producto Arroz en las columnas
D=1, G=1, C=1, SC=1, P=1, con ponderador nacional 0,22304% (fracción 0,0022304).
La hoja CANASTA IPC 2023=100, rango A6:H6, concuerda con el Anexo 2 del manual,
página impresa 102 / página PDF 109. La clave D1-G1-C1-SC1-P1 es una etiqueta de
trabajo del proyecto; no se presenta como un código oficial concatenado.

El manual, sección 4.1.1, página impresa 19 / PDF 26, aclara que los niveles
inferiores a producto no se divulgan. Por eso no podemos certificar equivalencia
con una variedad confidencial del INE ni inferir que el INE excluye integral,
basmati o risotto. Los estratos y decisiones aquí son reglas propuestas del IPW.
No se contactó al INE ni se consultó un catálogo público adicional de variedades.

Propuesta: seis candidatos al núcleo convencional (RP001, RP002, RP003, RP004,
RP008, RP010); tres candidatos a estratos especiales (RP005, RP007, RP009);
RP006 pendiente de composición. En RP009 también debe aclararse si es arroz
simple o mezcla preparada. No se asigna otra categoría INE a una mezcla sin
evidencia suficiente. Ninguna decisión equivale a aceptación de sus precios.

## 2. Tres decisiones independientes

1. **Homologación documental:** correspondencia propuesta con un producto de la
   canasta, fundada en atributos; mantener candidato/pendiente/excluido y motivo.
2. **Aceptación de observación:** precio de una variedad-vendedor-localización-fecha
   que supera los controles siguientes, bajo un protocolo aprobado.
3. **Admisión a un cálculo:** observaciones aceptadas y comparables entre períodos,
   con reglas de calendario, agregación y universo fijadas antes de calcular.

Hoy las diez filas son evidencia bruta revisada, no un panel aceptado ni una serie
calculable. La autorización para redactar esta propuesta no constituye aprobación
de sus decisiones ni permite cambiar retroactivamente los indicadores históricos.

## 3. Controles obligatorios por observación

| Control | Aceptar cuando | Si falta o no coincide |
|---|---|---|
| A. Universo | ID RP001–RP010 y decisión de elegibilidad aprobada | Fuera de cálculo; conservar como evidencia |
| B. Identidad | Código fuente + vendedor; marca, descripción, contenido y atributos compatibles con la ficha de variedad versionada | Cuarentena; no unir automáticamente por nombre ni por CLP/kg |
| C. Localización | La Reina y despacho respaldados en la misma sesión por UI o confirmación del usuario registrada con fecha | Contexto no verificado; no heredar una ubicación a otra sesión |
| D. Fuente y disponibilidad | Canal supermercado y vendedor identificado; producto comprable según evidencia de la misma captura | Agotado/no verificable: faltante, nunca precio cero |
| E. Precio | CLP positivo, por una unidad de la presentación; impuestos incluidos según evidencia/política documentada; sin condición discriminatoria | Precio observado se guarda, precio de cálculo queda vacío |
| F. Promoción | Condiciones visibles compatibles con compra individual, cualquier consumidor y medio de pago | Cupón, tarjeta, puntos, club o cantidad mínima: registrar aparte; no usar en el precio principal |
| G. Formato/calidad | Contenido, unidad, grado, grano, tratamiento e ingredientes relevantes conocidos; no deteriorado/liquidación de calidad distinta | Cambio de especificación o evidencia insuficiente: revisar antes de emparejar |
| H. Trazabilidad | Fecha local, instante con zona y precisión declarada, URL, versión de parser/reglas, evidencia mínima, decisión y responsable | Incompleto: no admitir a cálculo |
| I. Duplicados | Una observación canónica por variedad-vendedor-localización-día para este piloto | Resolver conflictos sin promediar duplicados ni seleccionar el menor precio |

Todos los controles deben cumplir y no debe haber incidencias abiertas. No existe
un umbral global de 95% que permita admitir filas erróneas. Se revisarán las diez
fichas; cada observación incorporada debe tener identidad y precio críticos correctos.
La ficha publicada en otra sesión no prueba retroactivamente vendedor, stock o
promoción de la captura original: sirve como apoyo, no como sustitución temporal.

### Identificadores

GTIN y SKU etiquetados por el comercio son opcionales: su ausencia no excluye un
producto si la identidad operativa es inequívoca. Mantener `codigo_fuente`, `Item`,
SKU y GTIN en campos separados, como texto y con ceros iniciales. Item no se
renombra SKU sin evidencia. Un checksum válido no confirma un GTIN asignado;
uno inválido no invalida el uso del número como código interno de Lider. No
corregir dígitos, ni crear equivalencias entre productos de marcas distintas.

### Precio normal, anterior y efectivo

El indicador principal usará el precio efectivo universal, no obligatoriamente un
precio normal. Precio normal ausente puede quedar vacío. Costaba se conserva
como precio anterior publicado; no sustituye un precio universal faltante ni se
usa como período anterior para calcular inflación. Las rebajas de RP001 y RP004
siguen pendientes de universalidad; no aplicar a ellas la devolución de tarjeta.

Para esta versión conservadora, si solo se observa una oferta condicionada y no
existe precio unitario universal verificable, no se calcula un precio principal.
No se descontarán puntos futuros, despacho del pedido, regalos o precios de packs
de unidades distintas. Packs y regalos requieren una regla específica posterior;
no se adoptan automáticamente todos los tratamientos especiales del manual.

No se exige compra ni llegar al pago para aceptar un precio publicado. Sí se
requiere evidencia explícita suficiente de sus condiciones; la ausencia de una
etiqueta de tarjeta en un fragmento aislado no demuestra universalidad. Fin de
vigencia desconocido no invalida por sí solo una observación contemporánea si
las demás condiciones están acreditadas; impide extrapolar ese precio a otros días.

## 4. Variedades, contenido y comparabilidad

El ID RP es interno del estudio, no del INE. Guardar marca, contenido, envase,
grado, grano, tratamiento y composición conocida. No asumir blanco, ingredientes
o ausencia de sazonador solo porque no aparecen en el título. Un atributo que no
se publica se marca no determinado y se evalúa si impide emparejar esa variedad.

Se puede calcular CLP/kg = precio por envase × 1000 / gramos como auxiliar.
No comparar niveles de CLP/kg de 800 g, 1 kg, basmati e integral como si fueran la
misma variedad. Cambios de tamaño, receta o grado disparan nueva versión y
revisión de calidad. No se empalman automáticamente series por mantener el código.

El núcleo convencional es una decisión de comparabilidad propuesta, no una
declaración de que todos sus productos son idénticos entre sí. Cada uno mantiene
su propia trayectoria y sus relativos se calculan consigo mismo entre períodos.

### 4.1. Prioridad de selección por Más vendidos

Por instrucción del usuario, se incorpora como criterio complementario de
selección la prioridad de productos que figuren primero cuando el comercio
identifique explícitamente el orden como **Más vendidos**. Se aplica únicamente
entre candidatos que cumplen los criterios de homologación y aceptación; no
resuelve faltantes de identidad, composición, disponibilidad o precio universal.

No se presume que Más relevantes, orden por defecto o posición en una búsqueda
equivalgan a ventas. Tampoco se deducen unidades vendidas, ingresos o cuotas de
mercado a partir de la posición. Si el comercio no confirma qué representa el
orden, se conserva como ranking declarado por el sitio, con sus límites.

Cuando se autorice una comprobación posterior, registrar etiqueta exacta del
orden, categoría o consulta y filtros, fecha y contexto de ubicación/modalidad,
posición observada, condición de patrocinado y referencia de evidencia. Una
posición patrocinada no se interpreta como posición por ventas. Si estos datos
no están disponibles, registrar desconocido/pendiente, nunca un valor supuesto.

**Estado de RP001–RP010:** verificación de Más vendidos pendiente para los diez;
sin prioridad por ventas asignada, posiciones de ventas desconocidas y patrocinio
sin verificar. No se consultó Lider para esta actualización ni se modificó la
selección actual. Su orden en los archivos no constituye ranking de ventas.

La prioridad sirve exclusivamente para selección. No se usa como ponderador ni
se convierte en pesos, por ejemplo mediante el inverso de la posición. Los
ponderadores y métodos de agregación se rigen por la sección 6. Una vez aprobado
el panel, cambios posteriores de ranking no sustituyen automáticamente variedades:
se mantiene el panel fijo y cualquier reemplazo requiere decisión documentada.

## 5. Faltantes, calendario y primera comparación

Para este piloto limitado: sin imputación ni arrastre automático. Mantener motivo
de falta (agotado, acceso bloqueado, condiciones de precio inciertas, cambio de
identidad). No sustituir con otra ficha, marca, tienda o precio futuro. Un control
humano del sitio detiene la captura y deja una incidencia; no significa catálogo vacío.

El próximo precio comparable permitiría un relativo entre dos fechas, no una
variación mensual validada. Para iniciar una serie mensual se propone:

- Fijar antes de capturar un calendario y un universo de variedades aprobado.
- Una observación aceptada por día programado; agregar repeticiones solo mediante
  una regla canónica, no ponderar más por consultar más veces.
- Propuesta conservadora de precio mensual: media aritmética de precios aceptados
  de los días programados; exigir todos los días del calendario para el precio
  mensual principal de esta primera versión. Publicar faltantes y excluir el mes
  del cálculo principal si está incompleto; no renormalizar pesos silenciosamente.
- Un calendario con una sola fecha no se declarará mes completo de observación
  diaria. Octubre de 2026 no adquiere historia previa a partir de esta captura.
- Elegir el primer mes completo bajo ese calendario como referencia experimental
  100; calcular cambios mensuales solo con el mes siguiente comparable.

La regla de completitud es una propuesta del IPW y deliberadamente estricta para
este piloto, no una exigencia atribuida al INE. Puede revisarse ex ante con versión
y análisis de sensibilidad; no ajustarse después para conseguir un resultado.

## 6. Ponderadores y alcance del resultado

0,22304% pertenece al producto nacional Arroz completo. No multiplicarlo por
diez, ni repartirlo entre marcas como si representara gasto observado. Tampoco
sumar filas PRODUCTO y SUBCLASE, que en este caso contienen el mismo peso.
El piloto no mide 0,22304% del consumo nacional por el solo hecho de observar arroz.

Tras aprobar universo y calendario podrá diseñarse un subíndice experimental de
arroz de un comercio/localización. Una media geométrica de relativos de un panel
fijo sería una opción a someter a validación; no se calcula hoy ni replica los
estratos confidenciales del INE. Integral, basmati y risottos no entrarán por
defecto al núcleo. No hay ponderadores propios por ventas para esos estratos.

## 7. Acta de aceptación y pendientes actuales

El acta por fila debe registrar: ID, versión de variedad, producto INE propuesto,
decisión del usuario/revisor, fecha, estado A–I, referencias de evidencia, motivos
de cuarentena/exclusión y fecha de vigencia de la decisión. Una revisión nueva no
sobrescribe evidencia bruta ni altera observaciones previas sin una corrección versionada.

Pendientes comunes: aprobación del protocolo y catálogo; universalidad de precios
y rebajas; controles de vendedor, disponibilidad, impuestos y contexto de cada
observación; homologación de casos especiales. No se infiere aprobación por silencio.
RP006 necesita composición; RP009, confirmar arroz simple frente a mezcla preparada.

Salida de esta etapa: matriz completa de diez filas, referencia INE trazable y
protocolo revisable. Salida no producida: diez productos habilitados para cálculo.
No se requiere consultar nuevamente Lider para revisar o aprobar estos documentos.

## 8. Fuentes locales y qué respalda cada una

- **Canasta IPC 2023=100.xlsx**, hoja CANASTA IPC 2023=100, A1:H6:
  jerarquía y ponderador. `_v1.xlsx` coincide en la misma hoja y rango, pero
  sus anotaciones de scrapeabilidad no se usan como criterio metodológico.
- **Manual metodológico IPC base 2023**: sección 4.1.1, p.19 / PDF 26
  (variedades no públicas); sección 5.6, p.37 / PDF 44 (precio universal);
  6.1.4, pp.55–56 / PDF 62–63 (ofertas y cambio de contenido);
  6.1.5, p.57 / PDF 64 (compras individuales y excepciones de calidad);
  6.1.6, p.58 / PDF 65 (reemplazos revisados); tabla 15, p.77 / PDF 84
  (agregación); 8.1.1, p.78 / PDF 85 (múltiples recolecciones);
  Anexo 2, p.102 / PDF 109 (Arroz y ponderación).
- **Datos locales del piloto**: tarjetas_2026-10-20.json y
  validacion_fichas_2026-10-20.json, sin nuevas consultas al comercio.

Las decisiones operativas propuestas se distinguen de lo que prescribe el manual.
El manifiesto fuentes_locales.json conserva rutas, huellas SHA-256 y localizadores.
