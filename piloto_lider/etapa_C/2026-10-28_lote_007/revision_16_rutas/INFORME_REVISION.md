# Revision de 16 rutas - avance del 28-10-2026

La revision sigue incompleta: ninguna de las 16 rutas se cerro. Tras la intervencion manual se navego Cuidado bucal, pero el control humano reaparecio durante la pagina 3. La pestaña integrada 2 queda disponible para retomar ese punto.

## Datos recuperados

113 codigos fuente distintos con filtro publicado Vendido por Lider, 39 nuevos respecto al consolidado anterior. La vista derivada vigente contiene **8.634 codigos**. Son codigos de URL, no SKU/GTIN confirmados ni productos aceptados para el IPW. Se guardaron 31 lecturas DOM en tres paginas; la tercera quedo interrumpida. Las anteriores tambien pueden tener carga parcial: navegarlas no acredita exhaustividad.

El contador vigente es 353 con el filtro Lider, frente a 282 del antecedente antiguo. Sin filtro, el sitio anuncia 1000+ y mezcla Lider y Marketplace. No se suman esos universos ni se declara completada la ruta antigua. La cola global de 564 rutas conserva sus entradas e incidencias, incluidas las 16 de esta revision. Lentes de descanso sigue pendiente de comprobacion; no se atribuye una nueva visita que no ocurrio.

## Cambio de estructura

La antigua ruta de Protectores diarios redirigio de super.lider.cl a www.lider.cl y mostro No se pudo encontrar esta pagina. Esto se verifico en esa ruta; no se extrapola a todas las URL antiguas. El indice visible Todas las categorias publica identificadores diferentes. Cuidado bucal cambia de 72387472_88733049 a 8527299_65867441. Su filtro Departamento muestra Cepillo dental, Enjuague bucal, Hilo dental y accesorios y Pasta dental; falta validar las URL individuales.

navegacion_vigente.json registra los enlaces publicados de los grupos pertinentes. No se inventaron URL sustituyendo IDs. La correspondencia semantica de grupo no acredita que ambos catalogos sean identicos.

## Contexto, precios y evidencia

Peñalolén y despacho siguen como referencia declarada. La interfaz nueva muestra envio y pickup sin acreditar una modalidad seleccionada; esto queda como contexto y no impide conservar precios. No se registraron direcciones precisas.

Los precios son finales con IVA incluido por criterio del proyecto. Se preservan actual, promocional con Rebaja y anterior Costaba; Costaba no se convierte en normal confirmado. Fechas promocionales nulas cuando no publicadas. El nuevo PUM usa barra y denominadores como 100gr, 100ml, EA, LT y MR: se conservan literalmente sin conversiones automaticas. Precio para el indice: nulo.

observaciones_revision.csv/json contiene las 113 observaciones finales por codigo de esta reanudacion. observaciones_provisionales.csv/json es una primera normalizacion de las mismas lecturas, no eventos adicionales. lecturas_tarjetas.json conserva URL, momento, filtro, texto y pagina. productos_consolidados.csv/json agrega 39 codigos y actualiza la vista de codigos conocidos cuando existe lectura posterior con precio. Los archivos anteriores no se reescribieron; las nuevas observaciones permanecen identificadas como provisionales por cambio de catalogo.

pertenencias_consolidadas.csv/json mantiene relaciones anteriores y agrega pertenencia al grupo nuevo, sin asignar subcategoria por inferencia. avance_revision.json conserva pendientes y antecedente de cada ruta. verificacion_local.json registra unicidad, precios positivos o nulos, cola conservada y las 11 huellas historicas coincidentes.

## Reanudacion

Tras resolver manualmente el control, comprobar categoria y filtro Vendido por Lider, terminar pagina 3 y continuar por enlaces publicados. Luego mapear y revisar las otras rutas autorizadas. No repetir todas las capturas; completar paginas insuficientes o modificadas. Ver PLAN_CONTROLES_ACCESO.md. No se programaron capturas diarias.
