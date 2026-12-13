# Etapa C — lote 004 — continuación parcial

## Resultado

Se recuperó la conexión tras reiniciar el enlace de la herramienta. El control humano previamente resuelto por el usuario no reapareció en las lecturas verificadas. Una llamada posterior de navegación dejó de responder y la consulta de recuperación tampoco respondió; se cierra esta continuación como parcial por fallo de conexión, sin atribuirlo a bloqueo de Lider.

- 175 lecturas guardadas; 2.053 apariciones válidas.
- 676 códigos fuente únicos en el lote; 611 nuevos frente al lote 003.
- Consolidado C001–C004: 3.259 códigos fuente únicos.
- 33 rutas con lectura, todas de Lácteos, Fiambrería y Huevos: 22 igualan el total anunciado y 11 quedan parciales.
- 74 rutas preparadas sin iniciar: 36 de Lácteos, Fiambrería y Huevos y las 38 de Panadería y Pastelería.
- Cola global pendiente: 723 rutas; conserva todas las incidencias de las categorías anteriores.

Los códigos de URL conservan ceros iniciales; no se afirman SKU/GTIN confirmados. Igualar un total es un control de conteo puntual, sin garantía de censo o catálogo estable.

## Cobertura de las rutas leídas

| Grupo | Subcategoría | Códigos orgánicos | Total anunciado | Estado |
|---|---|---:|---:|---|
| Fiambres y Embutidos | Jamón de Pavo y Pollo | 28 | 28 | igual_total_anunciado |
| Fiambres y Embutidos | Jamón de Cerdo | 54 | 60 | parcial |
| Fiambres y Embutidos | Mortadela y Otros | 17 | 17 | igual_total_anunciado |
| Fiambres y Embutidos | Jamón Serrano y Otros | 31 | 31 | igual_total_anunciado |
| Fiambres y Embutidos | Salame y Tocino | 35 | 35 | igual_total_anunciado |
| Fiambres y Embutidos | Patés | 28 | 28 | igual_total_anunciado |
| Fiambres y Embutidos | Salchichas | 40 | 40 | igual_total_anunciado |
| Fiambres y Embutidos | Parrilleros | 36 | 72 | parcial |
| Leche | Blanca | 11 | 31 | parcial |
| Leche | En Polvo | 29 | 43 | parcial |
| Leche | Leche sin Lactosa | 33 | 33 | igual_total_anunciado |
| Leche | Individuales | 14 | 46 | parcial |
| Leche | Saborizadas | 17 | 42 | parcial |
| Leche | Saborizantes | 14 | 36 | parcial |
| Leche | Leche Cultivada | 22 | 22 | igual_total_anunciado |
| Leche | Bebidas Vegetales | 19 | 19 | igual_total_anunciado |
| Bebidas Vegetales | Almendra | 13 | 13 | igual_total_anunciado |
| Bebidas Vegetales | Coco | 3 | 3 | igual_total_anunciado |
| Bebidas Vegetales | Avena | 8 | 8 | igual_total_anunciado |
| Bebidas Vegetales | Soya | 4 | 4 | igual_total_anunciado |
| Bebidas Vegetales | Arroz | 5 | 5 | igual_total_anunciado |
| Bebidas Vegetales | Chocolate | 4 | 4 | igual_total_anunciado |
| Bebidas Vegetales | Otras Bebidas Vegetales | 24 | 24 | igual_total_anunciado |
| Yoghurt | Batidos | 37 | 89 | parcial |
| Yoghurt | Trozos | 32 | 32 | igual_total_anunciado |
| Yoghurt | Infantiles | 29 | 48 | parcial |
| Yoghurt | Proteina | 44 | 44 | igual_total_anunciado |
| Yoghurt | Sin Lactosa | 27 | 27 | igual_total_anunciado |
| Yoghurt | Probióticos | 25 | 25 | igual_total_anunciado |
| Yoghurt | Formato Familiar | 12 | 32 | parcial |
| Yoghurt | Salud y Bienestar | 26 | 26 | igual_total_anunciado |
| Yoghurt | Base Vegetal | 3 | 3 | igual_total_anunciado |
| Yoghurt | Natural | 9 | 10 | parcial |

## Tratamiento y limitaciones

Peñalolén/despacho es referencia del usuario; despacho visible en la sesión. No se guarda dirección privada ni se verifica la comuna de forma independiente. Los históricos y su revisión geográfica permanecen intactos.

Los 28 productos del intento anterior se incorporan con sus eventos y fechas originales, junto con las nuevas lecturas. El consolidado conserva la última lectura con precio; no selecciona el mínimo. Los eventos anteriores siguen en sus archivos originales.

Los enlaces de seguimiento patrocinados se resuelven únicamente desde el destino público rd de su href, sin abrirlos. Se conserva el enlace original. Esas apariciones se recogen en la base, pero no acreditan pertenencia orgánica a la subcategoría y no se usan para igualar el total orgánico. Los registros de avance durante navegación contaban enlaces crudos; la cobertura reconciliada de este informe es la referencia para los conteos.

Normal, promocional explícito, actual y anterior «Costaba» se mantienen separados. Precios finales con IVA incluido por criterio aprobado. Fechas promocionales nulas si no se publican. Precio por peso no es total de una pieza. Se conserva el precio por unidad publicado aunque resulte incoherente con el contenido del título; requiere revisión antes del índice (por ejemplo, referencias de kg en envases pequeños). No se corrige por suposición. Contenidos y formato se interpretan solo desde títulos; SKU, GTIN, vendedor y detalles no acreditados quedan pendientes.

Sin aceptación automática para índice, fichas, compras o programación diaria. La rama Yoghurt/Natural fue la última guardada. La siguiente ruta prevista quedó sin lectura guardada y debe retomarse desde rutas_preparadas.json, contrastando avance.json y esta cobertura.

## Archivos

- productos_consolidados.csv / .json: vista acumulada.
- observaciones_lote004.json: eventos y texto fuente.
- lecturas_tarjetas.json: evidencia pública de listados.
- cobertura_lote004.csv / .json: conteos reconciliados.
- cola_pendiente_actualizada.json: cola global.
- pertenencias_lote004.csv / .json: relaciones orgánicas y apariciones patrocinadas; pertenencias anteriores conservadas por separado.
- verificacion_local.json: seis controles correctos, incluidos históricos y pendientes anteriores.

estado_intento.json, INCIDENCIA_ACCESO.md, estado_reanudacion.json, ACTA_REANUDACION.md y productos_parciales.csv son antecedentes de los intentos previos del lote. El estado vigente es resumen_lote004.json y este informe.
