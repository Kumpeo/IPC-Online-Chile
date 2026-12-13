# Reconciliacion de cobertura y taxonomia de 16 rutas

Revision realizada exclusivamente con evidencia local guardada hasta el 29-10-2026. Los calculos no usan consultas nuevas ni incorporan precios. Despues se intento una comprobacion de variantes en el navegador, interrumpida por control humano antes de abrir la ficha. No se programaron capturas. Base conservada: 9.272 codigos fuente; 16 rutas antiguas con incidencias y 564 entradas de cola global.

## Resultados que explican parte de las diferencias

Una misma identidad de producto puede aparecer en varias rutas. Sumar sus conteos produce doble conteo: jabon liquido corporal 69 + manos 73 incluye 20 compartidos, union 122; Toallas 100 + Tampones 21 incluye uno compartido, union 120. Son identidades observadas a lo largo de varias sesiones, no un inventario simultaneo.

Las categorias madres tienen productos observados solo a traves de subcategorias. Es posible describir la union jerarquica con trazabilidad, pero esos productos no deben etiquetarse como vistos directamente en la madre. Se proponen 101 relaciones derivadas, sin aplicarlas a la base ni crear productos nuevos.

| Categoria madre | Directos | Solo en subcategorias leidas | Union jerarquica propuesta | Ultimo contador publicado observado |
|---|---:|---:|---:|---:|
| Cuidado bucal | 271 | 55 | 326 | 353 |
| Jabones y accesorios baño | 189 | 12 | 201 | 233 |
| Protección femenina | 263 | 29 | 292 | 311 |
| Salud y bienestar | 166 | 5 | 171 | 187 |

La diferencia con el contador se conserva como comparacion descriptiva. No es un numero de SKU faltantes: el contador y la union no corresponden necesariamente al mismo momento ni universo. La pertenencia derivada depende de la jerarquia web observada y no equivale a homologacion INE.

## Matriz de las 16 rutas antiguas

| Indice | Ruta antecedente | Union directa de rutas propuestas | Con descendientes observados | Situacion taxonomica |
|---:|---|---:|---:|---|
| 0 | Cuidado Bucal / Pasta Dental | 125 | 125 | correspondencia_semantica_provisional |
| 1 | Cuidado Bucal / Cepillo Dental | 112 | 112 | correspondencia_semantica_provisional |
| 2 | Cuidado Bucal / Enjuague Bucal | 53 | 53 | correspondencia_semantica_provisional |
| 4 | Cuidado Bucal / Revisar Todo | 271 | 326 | correspondencia_semantica_provisional |
| 5 | Desodorantes y cuidado corporal / Desodorantes | 296 | 296 | correspondencia_semantica_provisional |
| 7 | Desodorantes y cuidado corporal / Revisar Todo | 296 | 296 | redireccion_verificada_muchos_a_uno; no_equivalencia_universos |
| 8 | Jabones / Jabón liquido | 122 | 122 | desdoblamiento_corporal_y_manos_propuesto |
| 12 | Jabones / Revisar Todo | 189 | 201 | categoria_ampliada_a_accesorios; no_equivalencia_universos |
| 14 | Protección femenina / Protectores diarios | 153 | 153 | correspondencia_semantica_provisional |
| 15 | Protección femenina / Toallas higienicas y tampones | 120 | 120 | desdoblamiento_Toallas_y_Tampones_verificado_UI |
| 18 | Protección femenina / Revisar Todo | 263 | 292 | correspondencia_semantica_provisional |
| 19 | Salud y suplementos / Vitaminas y suplementos | 117 | 117 | correspondencia_semantica_provisional |
| 20 | Salud y suplementos / Primeros auxilios | 73 | 73 | correspondencia_semantica_provisional |
| 22 | Salud y suplementos / Revisar Todo | 283 | 288 | separacion_Salud_y_Vitaminas_propuesta; requiere_validar_universo_antiguo |
| 23 | Cuidado adulto mayor / Lentes de descanso | Sin ruta Lider verificada | No calculable | sin_ruta_Lider_verificada; busqueda_solo_Marketplace |
| 27 | Cuidado adulto mayor / Revisar Todo | 119 | 119 | correspondencia_semantica_provisional |

Desodorantes y Revisar todo del grupo antiguo pueden acabar en la misma ruta nueva. Esa convergencia se registra sin duplicar productos y sin asumir que el antiguo cuidado corporal mantuvo su universo. Jabones y accesorios baño es una categoria mas amplia que Jabones. Salud y suplementos antiguo requiere validar una correspondencia propuesta con Salud y bienestar y Vitaminas, que hoy son ramas distintas en la evidencia guardada. Esa propuesta reune 283 identidades directas y 288 si se incorporan los descendientes de Primeros auxilios; no se aplica como cobertura oficial.

Lentes de descanso sigue sin ruta Lider verificada: la unica busqueda exacta guardada ofrecia Marketplace en el filtro vendedor. No se declara ausencia definitiva ni se incorporan esos productos ajenos a Lider.

## Evidencia de duplicados y lecturas

auditoria_paginas_acreditadas.json organiza 66 paginas con lecturas referenciadas por eventos ya normalizados. No se convierten lecturas de controles en datos. Se reconocen las dos etiquetas historicas de relacion organica para no perder los 242 codigos de grupo de Cuidado Bucal, cuyo conjunto union directo es 271. Un codigo puede repetirse entre paginas o sesiones; se conserva su historial y se deduplica para cada union.

El fichero comparacion_codigos_antecedentes.json permite examinar comunes y exclusivos de cada universo, pero exclusivos no significan altas o bajas porque cambiaron fechas y taxonomia.

## Aspectos que siguen sin resolverse

Se identificaron 20 pares ruta/codigo con anuncio de opciones adicionales en tarjetas guardadas. No se suman como SKU: es necesario comprobar si cada opcion posee codigo propio y precio disponible. Su posible efecto en el contador es una hipotesis, no una explicacion demostrada.

Se marcaron 130 pares ruta/codigo de Proteccion femenina y descendientes cuyos titulos describen, por ejemplo, protectores solares, shampoo o pasta dental. La regla por titulo solo prioriza revision; no corrige categorias, no elimina precios y no establece si la causa es clasificacion web, recomendaciones o publicidad. Esa causa requiere una comprobacion de interfaz centrada en el contenedor de producto.

Las diferencias finales de conteo persisten aun despues de revisar paginas de fin y desplazar Jabones hasta el final. No se repiten todas las capturas ni se cierran rutas solo por alcanzar ultima pagina. Tampones 21/21 se mantiene como coincidencia de conteo de una subruta, sin cerrar el antecedente combinado.

## Proximas comprobaciones concretas

1. Revisar una tarjeta publicada fuera de tipo para distinguir resultado de categoria, recomendacion y patrocinio mediante etiquetas visibles; preservar su precio y pertenencia de origen en cualquier caso.
2. Revisar una opcion adicional publicada para comprobar identidad y presentacion; solo agregar codigos efectivamente observados, sin calcular cantidades por el numero de opciones.
3. Validar el mapeo de universos antiguos: cuidado corporal, jabones/accesorios y separacion salud/vitaminas. Mantener propuestas separadas de clasificaciones aceptadas.
4. Tras evidencia nueva, recalcular conjuntos y dar cierre operativo con incidencia solo bajo el criterio de aceptacion aplicable; no equipararlo a exhaustividad de SKU.

## Conservacion y validacion

La base de precios, pertenencias, cola e historicos no se modificaron. Se verificaron los hashes de la carpeta antecedente y de los 11 archivos historicos, uniones deduplicadas, 16 indices unicos y ausencia de cierres automaticos. Los datos derivados son propuestas separadas en esta carpeta.

Peñalolén y despacho permanecen como referencia declarada; discrepancia UI La Reina y revision geografica independiente pendientes. No se cambio direccion ni se guardaron datos precisos. Se conservan precios finales IVA por criterio del proyecto, normal/promocional y sus incertidumbres previas, fechas solo publicadas, PUM literal, GTIN/SKU no confirmados y precio indice no asignado. Sin capturas diarias.

## Punto de continuacion tras control humano

Al reconectar la pestaña existente Cuidado Bucal pagina 9 y revisar su DOM aparecio Robot or human? antes de navegar al caso de opciones. La ficha 00770202618026 no se abrio y no se valido ninguna variante nueva. La pestaña 2 queda disponible; checkpoint.json conserva estado, objetivo y URL. No se realizaron acciones sobre el control. El informe local, las propuestas y todas las incidencias se mantienen; base 9.272 sin cambios.
