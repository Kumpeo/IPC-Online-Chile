# Comprobación complementaria: disponibilidad y condiciones del precio

Fecha: 22 de octubre de 2026. Alcance: núcleo fijo de seis arroces, La Reina, despacho; contexto confirmado por el usuario. Esta continuación consultó únicamente las fichas RP003 y RP008 y después intentó abrir los términos del comercio.

## Resultado

| Control | Resultado | Evidencia y límite |
|---|---|---|
| RP003, Miraflores grado 2 largo ancho, 1 kg | Señal de disponibilidad comprobada | Botón Agregar al carro visible y habilitado; vendedor Lider; 13:58:29 hora de Santiago (16:58:29 UTC). |
| RP008, La Romana grado 1 grano largo, 800 g | Señal de disponibilidad comprobada | Botón Agregar al carro visible y habilitado; vendedor Lider; 13:58:39 hora de Santiago (16:58:39 UTC). |
| Universalidad de los precios de los seis | Pendiente | No se obtuvo una declaración aplicable que descarte condiciones de pago, membresía, cupón o cantidad mínima para los precios observados. |
| Impuestos incluidos en los precios de los seis | Pendiente | No se obtuvo confirmación empírica o documental aplicable del comercio. |

Los seis productos cuentan ahora con una señal de Agregar al carro observada durante las continuaciones de hoy. Solo RP003 y RP008 se comprobaron en esta continuación. Las señales no fueron simultáneas ni garantizan inventario físico o despacho efectivo. Se esperó la carga de la interfaz: la ausencia inicial del botón no se interpretó como falta de stock. No se agregaron productos al carro.

Esta evidencia posterior no acredita retrospectivamente disponibilidad en el instante de lectura de cada precio. El consolidado suplementado conserva `timestamp_utc` del precio y `disponibilidad_ui_lectura_precio`; añade la fuente y hora independiente de las dos comprobaciones posteriores. Para los otros cuatro se conserva su evidencia previa sin inventar una nueva hora de disponibilidad.

## Universalidad e impuestos

Al abrir [Términos y condiciones de Lider](https://www.lider.cl/ayuda/articulo/terminos-y-condiciones/94565deaa82842389a0665f0706f6b8f) reapareció el control humano. Se detuvieron las consultas a Lider sin interactuar con el control. La evidencia está en `bloqueo_terminos.json` y `bloqueo_terminos.png`.

Como antecedente normativo, [SERNAC, 14 de abril de 2021](https://www.sernac.cl/portal/604/w3-article-62710.html) explica que debe informarse el precio final, incluido el IVA. Esa exigencia no demuestra por sí sola que los seis precios observados la cumplan. No se suma un 19 % ni se modifica el valor publicado.

Para cerrar impuestos falta una declaración vigente del comercio aplicable al precio mostrado de estos productos, con URL, fecha y texto de respaldo. Para cerrar universalidad falta evidencia aplicable a los precios unitarios observados que permita excluir restricciones de medio de pago, membresía, cupón o cantidad mínima. Una condición general solo será suficiente si cubre estos precios y no hay condiciones particulares contradictorias. Separar visualmente beneficios de tarjeta del precio principal aporta un indicio; no prueba universalidad.

Los beneficios de tarjeta no se descuentan del precio principal. El precio anterior publicado se conserva separado del precio normal. No se verificó Más vendidos ni se utilizó como ponderador. No se contactó al comercio.

## Estado de aceptación y trazabilidad

Se mantienen seis candidatos y cero observaciones aceptadas para el índice: `condicion_universal_verificada=false`, `impuestos_incluidos_verificados=false`, `observacion_aceptada=false` y `apto_indice=false`. Cerrar estos dos pendientes tampoco sustituye la revisión final de todos los controles del protocolo.

Archivos de esta continuación:

- `disponibilidad_RP003_RP008.json`: dos eventos de lectura de la interfaz.
- `consolidado_seis_suplementado.json`: vista complementaria de las seis observaciones previas; sin nuevos precios ni aceptación retroactiva.
- `bloqueo_terminos.json` y `bloqueo_terminos.png`: interrupción al abrir términos.
- `verificacion_local.json`: controles de integridad y alcance.

Se preservan las capturas y actas anteriores, el catálogo y el protocolo aprobados. No se amplió el piloto, no se compró y no se programaron capturas diarias. La comprobación documental queda pendiente; esta acta no autoriza futuras consultas ni contactos.
