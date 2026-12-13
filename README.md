# IPC Online Chile

Proyecto de tesis de magíster para construir un Índice de Precios Web (IPW) y evaluar su capacidad para analizar y anticipar el IPC oficial del INE.

## Estado de esta versión

Respaldo publicado el 13 de diciembre de 2026. Última comprobación web registrada: 31 de octubre de 2026. Esta publicación no ejecuta nuevas consultas ni programa capturas.

- Diseño general: [base y protocolo v2.1](diseno_base/README.md).
- Desarrollo y antecedentes: [piloto Lider](piloto_lider/README.md).
- Base normalizada vigente: **9.272 códigos fuente únicos**, sin confirmar su equivalencia con SKU o GTIN. [Consolidado](piloto_lider/etapa_C/2026-10-28_lote_007/revision_16_rutas/2026-10-29_cuidado_bucal9/productos_consolidados.json).
- La evidencia complementaria posterior se conserva por fecha y no implica incorporación automática a la base aceptada.
- [Última evidencia y punto de reanudación](piloto_lider/etapa_C/2026-10-28_lote_007/revision_16_rutas/2026-10-31_vitaminas_p3/INFORME.md): Vitaminas y Suplementos, página 3, 33 tarjetas y 122 resultados publicados; control humano al continuar Desodorantes, página 8.

## Criterios vigentes

Máxima cobertura observable de productos por comercio, categoría y subcategoría. Conservar precio normal y promocional, fechas promocionales cuando se publiquen, marca, descripción, formato, unidad y tipo de unidad, precio por unidad de medida, disponibilidad, identificadores, URL y fecha de observación. Precios finales con IVA incluido. La prioridad por “Más vendidos” no se usa como ponderador y requiere verificación explícita.

La dirección no es obligatoria: la ubicación es contexto. Para Lider, la referencia solicitada es Peñalolén y despacho; se preservan los históricos y la discrepancia observada con La Reina como revisión geográfica pendiente.

## Pendientes conservados

- Conciliar cobertura y taxonomía de las 16 rutas; los totales publicados y las uniones históricas no acreditan por sí solos cobertura exhaustiva.
- Verificar identificadores y códigos de variantes, homologación INE y categorías mixtas del comercio.
- Resolver el control humano antes de reanudar Desodorantes, página 8, con Vendido por Lider; comprobar nuevamente el estado del sitio por el tiempo transcurrido.
- Mantener las incidencias y propuestas separadas de los datos aceptados. No hay programación de capturas diarias.

## Validación local

Desde la raíz, con Python:

```sh
python -m unittest discover -s piloto_lider/tests -v
```

Publicación verificada con 27 pruebas locales aprobadas. Estas pruebas no consultan Lider ni certifican precios actuales. El extractor inicial conserva reglas propias de esa etapa; el diseño general v2.1 documenta los criterios posteriores.

Los archivos históricos, capturas e informes se conservan como evidencia del desarrollo. Las rutas locales registradas en antecedentes pueden requerir adaptación en otra máquina.
