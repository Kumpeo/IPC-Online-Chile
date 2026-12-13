# Diseño común de la base IPW — v2.1

Fecha: 27 de octubre de 2026. Estado: actualización documental solicitada por el usuario. Alcance de diseño: todos los comercios, categorías y subcategorías que se incorporen al proyecto, buscando la mayor cobertura observable de SKU. No autoriza ni ejecuta nuevas descargas o programación.

## 1. Objetivo y unidad de observación

Conservar el catálogo y los precios publicados con la mayor cobertura posible dentro del alcance y acceso permitido de cada comercio. La base no queda limitada al núcleo de seis arroces: este se conserva como referencia histórica del piloto. La mayor cantidad de filas no equivale a mayor representatividad del gasto ni constituye un ponderador.

Separar producto, vendedor, clasificación, contexto de entrega, observación y promociones. Un producto puede pertenecer a varias categorías y tener varias ofertas simultáneas; esas relaciones no deben duplicar su precio en un cálculo. Distinguir catálogo observado, precio utilizable y producto homologado para un índice.

## 2. Entidades y campos

Los identificadores internos siguientes son claves del proyecto, no códigos del comercio ni del INE. Los códigos publicados se guardan como texto con ceros iniciales. Los campos no publicados o no obtenidos quedan nulos con motivo, nunca se inventan.

| Entidad | Clave | Campos principales |
|---|---|---|
| Comercio y vendedor | `comercio_id`, `vendedor_id` | Nombre, dominio, canal, vendedor publicado, relación comercio/marketplace, moneda habitual |
| Categoría del comercio | `categoria_id` | Comercio, código original si existe, nombre original, URL, padre, ruta completa, nivel, fecha/versionado y estado de captura |
| Producto y versión | `producto_id`, `version_producto_id` | Comercio, código fuente, SKU publicado, Item publicado, GTIN publicado y estado de validación, marca, descripción, contenido neto, unidad de medida, presentación/tipo de unidad, unidades por pack, atributos relevantes y URL |
| Producto–categoría | `version_producto_id`, `categoria_id` | Ruta original, fecha de observación, evidencia y clasificación principal analítica si se define |
| Contexto de observación | `contexto_id` | País, región/comuna o área comercial, local si es público, modalidad de entrega, moneda, vendedor/canal, método y fecha de validación del contexto; sin dirección privada |
| Observación de precio | `observacion_id` | Versión de producto, contexto, instante UTC, fecha/hora local y zona, precisión temporal, URL, precio normal, promocional, actual y anterior publicados, precio por unidad de medida, disponibilidad, evidencia, versión del método y controles de calidad |
| Promoción | `promocion_id` | Observación, precio promocional publicado, etiqueta original, condiciones, mecanismo/origen cuando aparezca, cantidad mínima/máxima si se publica, inicio/término publicados, precisión de fechas, evidencia y estado de lectura |
| Homologación | `mapeo_id` | Versión de producto/categoría, clasificación del estudio, producto y jerarquía INE cuando corresponda, versión de canasta, estado, fundamento, revisor y vigencia |
| Ejecución y cobertura | `ejecucion_id` | Alcance autorizado, comercio/contextos/categorías previstos, inicio/fin, páginas previstas si se conocen, páginas leídas, productos únicos, observaciones, duplicados, faltantes, bloqueos y estado de completitud |
| Evidencia y decisiones | `evidencia_id`, `decision_id` | Archivo/referencia local, URL, momento, huella, campos respaldados, incidencias, decisión, responsable y versión de reglas |

La subcategoría no es un nivel fijo universal: la jerarquía admite tantos niveles como publique cada comercio. En una exportación se podrán mostrar columnas `categoria_original`, `subcategoria_original` y `ruta_categoria_completa`, preservando los niveles adicionales. Las clasificaciones originales y la homologación INE se mantienen separadas; una categoría sin mapeo INE puede permanecer en el catálogo.

## 3. Diccionario de precios y unidades

| Campo | Regla |
|---|---|
| `precio_normal_publicado` | Solo si la fuente lo identifica como normal, regular o equivalente documentado. Ausencia: nulo. |
| `precio_promocional_publicado` | Precio monetario promocional explícito, cualquiera sea el mecanismo de la promoción. No excluir por tarjeta, cupón, membresía o cantidad; conservar esas condiciones. |
| `precio_actual_publicado` | Valor principal mostrado cuando la fuente no permite identificarlo como normal o promocional. No reclasificarlo por suposición. |
| `precio_anterior_publicado` | “Antes”, “costaba” o tachado sin identificación suficiente como normal. Mantener etiqueta original; no usar como observación histórica ni normal automáticamente. |
| `precio_por_unidad_publicado` | Importe, moneda y denominador exactos de la fuente; registrar si corresponde al normal, promocional, actual o no especificado. Varias referencias se conservan en registros separados. |
| `precio_por_unidad_calculado` | Auxiliar opcional separado, con fórmula, precio de origen y conversión; nunca se presenta como publicado. |
| `contenido_neto`, `unidad_medida` | Cantidad y unidad del contenido, por ejemplo 800 y g. Conservar texto original y normalización separada. |
| `tipo_unidad_presentacion` | Bolsa, botella, caja, unidad, pack, venta a granel, etc., solo según información disponible. |
| `unidades_por_pack` | Conteo de piezas si se publica. No confundir pack de seis con seis kg ni con precio de una pieza. |
| `inicio_promocion`, `termino_promocion` | Solo si aparecen. Conservar texto, fecha normalizada si es inequívoca y precisión. No completar año, hora o fecha faltante por conjetura. |

Los precios al consumidor en Chile se tratan como finales con IVA incluido, conforme al criterio indicado por el usuario. Registrar `tratamiento_impuestos=final_iva_incluido_por_criterio` y separar cualquier comprobación empírica. No agregar 19 %. Para comercios de otros países o precios explícitamente netos registrar la diferencia y revisar; no extender ese criterio sin evidencia. El despacho u otros cargos por pedido permanecen separados del precio del producto.

Una devolución futura, puntos, regalos o porcentaje de descuento no son por sí solos un precio promocional monetario publicado: conservar el beneficio y no calcular un precio neto ficticio. Si se publica el precio monetario condicionado, guardarlo con su condición. Varias promociones se conservan separadas, sin sumar beneficios ni escoger silenciosamente la menor. Una promoción “2 por $X” conserva el total y las dos unidades requeridas; no se transforma en precio publicado de compra individual.

Ejemplo: una bolsa de 800 g con precio actual de $1.000 y referencia $1.250/kg conserva ambos valores; no se guarda $1.250 como precio de la bolsa. Si la etiqueta no indica normal/promocional, esos dos campos quedan vacíos y $1.000 permanece en actual.

## 4. Identidad, versiones y duplicados

Identidad dentro del comercio: código fuente publicado más comercio; vendedor y contexto distinguen ofertas. Si no hay código fiable, usar ID interno con URL y atributos como evidencia, señalando identidad provisional. Item, SKU y GTIN se mantienen distintos. Un GTIN matemáticamente válido no acredita asignación; códigos con checksum inválido pueden seguir siendo códigos internos. No inventar SKU ni corregir dígitos.

Cambios de tamaño, pack, receta, grado o presentación generan revisión y versión de producto; el código por sí solo no garantiza continuidad. La equivalencia entre comercios requiere validación del producto y presentación exactos; no unir por nombre, marca o precio/kg solamente.

Una aparición del mismo producto en dos categorías genera dos relaciones de clasificación y una identidad de producto. La pertenencia múltiple no duplica el universo al agregar. Conservar eventos de observación y sus horas; resolver la selección temporal para análisis mediante regla explícita posterior, sin eliminar conflictos ni elegir siempre el precio más bajo.

## 5. Cobertura y salidas

Objetivo de cobertura: recorrer, cuando se autorice cada ejecución, categorías, subcategorías y páginas accesibles dentro del alcance acordado, incluyendo productos sin promoción, con campos faltantes o sin stock cuando sean observables. Conservar estado y motivo de falta. No llamar censo completo a una ejecución parcial. Registrar límites del sitio, acceso, paginación y contexto; el número anunciado por el comercio puede diferir por variantes o duplicados.

Medir por comercio, contexto y ruta: apariciones, productos únicos, ofertas de vendedor, precios presentes, normal/promocional presentes, unidades interpretables, duplicados y pendientes de homologación. Calcular porcentaje de cobertura solo con denominador conocido y comparable; si no existe, informar recuentos y cobertura indeterminada. No convertir cero resultados por bloqueo en cero productos existentes.

El orden “Más vendidos”, cuando esté expresamente identificado, podrá priorizar el recorrido; no limita la meta de cobertura ni aporta ponderaciones. Orden por defecto, relevancia, patrocinio y posición no demuestran ventas.

Salidas de diseño: almacenamiento bruto mínimo permitido y sin datos privados; tablas depuradas con referencias; vistas exportables por comercio, categoría, subcategoría y fecha, con promoción en tabla hija para no duplicar productos. Herramientas gratuitas previstas: Python, Parquet y DuckDB o SQLite; adaptadores por comercio. Este documento no implementa módulos, migraciones ni conexiones.

## 6. Relación con el índice y migración documental

Capturar precios condicionados es parte del diseño y no requiere demostrar universalidad para guardarlos. La elección entre normal, promocional, actual o escenarios separados para calcular el IPW queda pendiente de definición metodológica. No mezclar series por conveniencia ni adoptar automáticamente el menor precio. Los conteos de SKU y rankings no sustituyen ponderadores de gasto.

La base ampliada no admite automáticamente todas sus filas a un índice ni cambia la homologación de los seis arroces. Los archivos históricos conservan sus campos y decisiones. Una futura migración, autorizada aparte, deberá conservar importes, fechas, etiquetas, procedencia y distinguir nulos de ceros. No reetiquetar antiguos precios actuales como normales o promocionales sin respaldo. El protocolo general v2.1 acompaña este diseño.

## 7. Contexto opcional y corrección geográfica — v2.1

Dirección personal no obligatoria; no almacenar calle ni número. Ubicación (comuna/local/área) y modalidad son atributos opcionales de contexto: si se conocen, guardar valor y fuente; si no, nulo con motivo no determinado. Una ubicación desconocida no impide conservar productos o precios públicos. Solo resolver localización cuando el comercio la exija para mostrar precios; no exigir sesión autenticada por defecto.

Añadir al contexto: `estado_contexto` (observado, declarado_usuario, no_determinado, contradictorio o revision_pendiente), `fuente_contexto`, `fecha_declaracion`, `alcance_temporal_declaracion` y referencia de evidencia. La clave interna de contexto admite ubicación nula; no heredar una comuna antigua para llenar el dato. Mantener estabilidad cuando sea posible para análisis longitudinal y señalar cambios antes de calcular variaciones.

Referencia actual Lider: Peñalolén/despacho declarada por el usuario. No modificar geografía de observaciones antiguas por inferencia. Para los registros históricamente etiquetados La Reina, guardar una anotación separada con archivo/ID, etiqueta original, fecha de anotación, motivo y estado revision_geografica_pendiente; no alterar el precio ni afirmar Peñalolén retrospectivo.

Esta revisión no migra las tablas históricas ni ejecuta código de captura. Sustituye v2.0 en el tratamiento del contexto.
