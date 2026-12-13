# Plan de comprobaciones operativas y calendario — propuesta v0.1

Preparado: 22 de octubre de 2026. Zona horaria: America/Santiago.
**Estado: pendiente de aprobación del plan, calendario y ejecución.**
El protocolo de diseño v1.0 y el núcleo ya están aprobados; este documento no
reabre esas decisiones. Solo usa archivos locales. No se consultó Lider,
ejecutaron capturas, iniciaron sesión, programaron tareas ni aceptaron precios.

## 1. Objetivo y productos

Obtener evidencia suficiente para aceptar o dejar en cuarentena observaciones de
los seis arroces del núcleo, sin incorporar productos ni cambiar variedades.
No se requiere comprar, agregar al carro o llegar al pago. No se considerará
verificación de una oferta la mera ausencia de condiciones en un fragmento.

| ID | Identidad que debe conservarse | Código fuente | Item histórico | Punto particular |
|---|---|---|---|---|
| RP001 | Miraflores grado 1 grano largo, bolsa 1 kg | 00780261500655 | 286711 | Verificar condiciones de la rebaja si continúa; precio anterior no es precio normal |
| RP002 | Tucapel grado 2 grano largo, bolsa 1 kg | 00780142022013 | 275109 | No confundir con RP010: misma marca y grado, distinto código y descripción |
| RP003 | Miraflores grado 2 largo ancho, bolsa 1 kg | 00780261500657 | 5097656 | Conservar grado 2 y tipo de grano; no intercambiar con RP001 |
| RP004 | Miraflores grado 1 pregraneado, bolsa 1 kg | 00780261500656 | 242330 | Conservar tratamiento pregraneado; verificar condiciones de rebaja si continúa |
| RP008 | La Romana grado 1 grano largo, bolsa 800 g | 00780465140020 | 5079626 | Confirmar 800 g; CLP/kg = precio × 1000/800, sin convertir el envase en 1 kg |
| RP010 | Tucapel Extra Fino grado 2 largo fino, 1 kg | 00780142000224 | No publicado | Item, SKU y GTIN ausentes no bloquean por sí solos; identidad operativa sí debe ser inequívoca |

Los códigos son identificadores de fuente, no GTIN confirmados. Los Item son
antecedentes, no valores que se deban forzar si el sitio cambia. Los precios
anteriores son históricos: un nuevo precio diferente puede ser un cambio real;
requiere verificar la lectura, no rechazarlo solo por diferir.

## 2. Secuencia de cada sesión propuesta

1. El usuario confirma la localización La Reina y modalidad despacho para esa
   sesión; si hace falta acceder a su cuenta, lo completa personalmente. Guardar
   fecha y método de confirmación, no dirección, nombre, cookies o credenciales.
   No inferir destino de la frase despacho desde local a Peñalolén.
2. Comprobar acceso normal. Ante control humano, bloqueo o restricción expresa,
   detener la sesión; registrar alcance de lo leído. No resolver controles,
   cambiar identidades de acceso ni usar otra vía para continuar la captura.
3. Revisar una vez las seis fichas conocidas, secuencialmente, sin paginación,
   búsquedas de reemplazos o productos relacionados. Esperar la carga real; no
   confundir una pantalla incompleta con una ficha sin producto. La sesión se
   detiene al terminar las seis o al encontrar un bloqueo.
4. Para cada producto, guardar un registro de observación con los controles de
   la sección 3 y evidencia pública mínima recortada. Separar evidencia de esa
   sesión de la captura del 20 de octubre.
5. Revisar localmente la lectura contra la evidencia. No repetir consultas para
   elegir un precio menor ni promediar conflictos. Si hace falta una relectura
   por error de extracción, queda fuera del presupuesto propuesto y se somete a
   decisión, nunca se ejecuta como bucle automático.

Presupuesto de prueba propuesto: dos sesiones de hasta seis fichas, máximo doce
observaciones candidatas de producto-fecha. Los contextos y evidencia de
condiciones generales, si se requieren, se limitan al mismo comercio y se
documentan; no habilitan nuevas categorías, cuentas o pruebas de compra.

## 3. Controles y evidencia para cada producto

| Control del protocolo | Qué comprobar | Evidencia y salida |
|---|---|---|
| A. Universo | ID dentro de los seis aprobados | Catálogo v1.0; ya cumple documentalmente, sin aceptar el precio |
| B. Identidad | Código/URL, vendedor, marca, título, contenido, grado, grano y tratamiento relevantes | Ficha o tarjeta de la misma sesión; atributos desconocidos explícitos y evaluación de si impiden identificar |
| C. Localización | La Reina y despacho en esa sesión | UI o confirmación expresa del usuario con fecha/hora y referencia; sin dirección privada |
| D. Disponibilidad | Vendido por Lider en supermercado y posibilidad de compra individual visible | Señal UI; no equivale a inventario garantizado ni requiere carro/pedido |
| E. Precio | CLP positivo, unidad de venta, cantidad/contenido y tratamiento de impuestos | Bloque de precio más evidencia aplicable de impuestos; si es incierto, precio de cálculo vacío |
| F. Promoción | Precio unitario accesible sin tarjeta, membresía, cupón, puntos o mínimo de unidades | Condiciones completas pertinentes, sin transacción; separar actual, anterior y beneficios. Si no se acredita universalidad, cuarentena |
| G. Formato/calidad | Presentación consistente y sin cambio relevante de receta/contenido/calidad | Atributos e incidencias; no empalmar por código si cambió la variedad |
| H. Trazabilidad | Instante con zona, fecha local, precisión, URL, versión de parser/reglas y evidencia | Identificador de sesión, referencia de evidencia, responsable y decisión registrada |
| I. Duplicados | Una observación canónica por variedad-vendedor-localización-fecha | Revisión local; conflicto no resuelto queda fuera del panel aceptado |

Se utilizan estados cumple / no cumple / pendiente / no aplica justificado.
Todos los controles obligatorios deben cumplir; no aplica exige razón explícita
para el subcampo, no puede saltarse un control obligatorio. La observación solo
se acepta tras revisión documentada y sin incidencias abiertas. El acta no se
rellena con resultados esperados como si hubieran sido observados.

GTIN/SKU y precio normal son opcionales. La falta de universalidad no lo es.
Si la oferta desaparece, se documenta el precio unitario actual y sus condiciones;
no se fuerza la existencia de precio anterior. Si no se publica fin de vigencia,
no se extrapola el precio a otras fechas. No restar el beneficio de tarjeta One
ni Pesos Mi Club del precio principal.

Más vendidos continúa pendiente. No bloquea la aceptación operativa del núcleo
fijo ya aprobado, no asigna pesos y no autoriza recorrer el catálogo para buscar
otros candidatos. Los otros cuatro productos siguen fuera de estas sesiones.

## 4. Resultados esperados y cierre operativo

- Acta de sesión con acceso, contexto, fichas efectivamente leídas e incidencias.
- Ficha A–I por cada uno de los seis, con resultados y evidencia, no solo un
  porcentaje global de acierto.
- Comparación de identidad entre sesiones para cada producto; un cambio de
  precio por sí solo no es un fallo de comparabilidad.
- Acta de cierre: aceptable para seguimiento / cuarentena / no disponible.
  El cierre del núcleo requiere seis de seis con identidad operativa y una
  observación aceptable en cada sesión. Esta doble comprobación es una propuesta
  de prueba, no una garantía de estabilidad futura ni un requisito oficial INE.
- Si falla uno, no se reemplaza ni se reduce el universo silenciosamente: se
  conserva el panel fijo y se informa qué impide iniciar el mes de referencia.

La revisión documental y de resultados puede continuar sin acceder al sitio.
La captura original no se habilita retroactivamente por una prueba posterior.
Los doce registros candidatos no son doce variedades ni un índice mensual.

## 5. Calendario propuesto para aprobación

Todas las horas son de Santiago. Las fechas son propuestas; no hay eventos,
recordatorios, automatizaciones o consultas creadas. Si la aprobación llega
después de una fecha, no se ejecuta retroactivamente: se reprograma antes.

| Fecha | Hora objetivo | Actividad | Condición |
|---|---|---|---|
| Lunes 26-10-2026 | 10:00–10:45 | Primera comprobación asistida de las seis fichas | Aprobar plan y autorizar expresamente esta sesión; usuario disponible para contexto/acceso |
| Martes 27-10-2026 | Sin horario obligatorio | Revisar localmente las seis actas, pendientes y errores | Sin nuevas consultas; no sustituye evidencia faltante |
| Miércoles 28-10-2026 | 10:00–10:45 | Segunda comprobación asistida de las mismas seis | Autorización expresa y acceso normal; detener si reaparece bloqueo |
| Jueves 29-10-2026 | Sin horario obligatorio | Acta de cierre y decisión sobre inicio de seguimiento | No implica aprobación automática del calendario diario |
| 01-11 a 30-11-2026 | Objetivo 10:00; ventana 10:00–10:30, todos los días | Calendario candidato de observación diaria del mismo núcleo | Solo tras cierre operativo, aprobación y autorización separada del seguimiento diario |
| 01-12-2026 | Sin horario obligatorio | Auditoría local del mes de noviembre | Revisar cobertura; no completar faltantes consultando precios actuales |
| 01-12 a 31-12-2026 | Misma ventana, todos los días | Segundo mes candidato para comparar con noviembre | Fase orientativa; no cubierta por la aprobación de las pruebas iniciales |
| 04-01-2027 | Sin horario obligatorio | Revisión local de diciembre y eventual primera variación mensual | Solo con ambos meses aceptados y motor/agregación validados; no se autoriza cálculo ahora |

La hora diaria busca consistencia, no optimización conocida del sitio. La ventana
debe ajustarse antes de su aprobación si no es viable, especialmente fines de
semana. El calendario de noviembre incluye domingo 1 y todos los fines de semana:
30 fechas × 6 productos = **180 observaciones previstas**, no garantizadas.
Diciembre tendría 31 × 6 = **186**; son cifras de planificación, no resultados.

En seguimiento diario, máximo una observación canónica por producto/día. Si una
sesión queda incompleta o fuera de ventana, registrar el hecho; una captura fuera
de ventana queda como diagnóstica hasta una decisión versionada, no rellena
automáticamente la fecha del calendario principal. No hay reintentos de red
automáticos previstos. Un bloqueo hace registrar faltantes y detener la sesión;
el plan no concede autorización para superar el impedimento.

Noviembre solo será base experimental 100 si el calendario se aprueba antes de
iniciarlo, se acepta el núcleo y cada producto cumple las 30 fechas de esta
versión conservadora. Si no, se pospone el mes base; no se reconstruye historia
de días sin observación ni se renormaliza el universo. Diciembre sería el primer
mes potencialmente comparable, no una promesa de disponer de un índice listo.

## 6. Decisiones concretas solicitadas al usuario

1. Aprobar este plan de comprobaciones, incluido el alcance de dos sesiones de
   seis fichas, sus evidencias y el criterio de cierre operativo.
2. Confirmar o ajustar las fechas/horas del 26 y 28 de octubre, y autorizar
   expresamente esas dos comprobaciones asistidas cuando corresponda.
3. Considerar noviembre diario como calendario candidato. Aprobarlo no supone
   autorizar la fase de diciembre ni automatizar tareas; la ejecución diaria se
   decide separadamente tras conocer el cierre operativo del 29 de octubre.

Hasta recibir esas decisiones no se consulta Lider ni se ejecutan capturas.
No se pide aprobar nuevamente la composición del núcleo o las reglas v1.0.

## 7. Archivos y fuentes locales

Fuente vigente: catalogo_aprobado_v1_0.json y PROTOCOLO_ACEPTACION_v1_0.md.
Contexto de pendientes: datos/validacion_fichas_2026-10-20.json y el informe
VALIDACION_IDENTIFICADORES_OFERTAS.md. No hay evidencia nueva de Lider.

plan_operativo_v0_1.json contiene seis listas de comprobación inicializadas como
pendientes y las fechas propuestas de noviembre. No es una configuración activa
ni un archivo que un programador de tareas esté leyendo. No se cambian los
indicadores de aprobación o aptitud del catálogo vigente.
