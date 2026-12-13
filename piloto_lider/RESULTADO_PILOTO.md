# Resultado del piloto — 20 de octubre de 2026

Prueba asistida realizada: **10 tarjetas reales de arroz, 10 códigos distintos y 2 rebajas publicadas**. Archivo: datos/arroz_la_reina_despacho_2026-10-20.csv. No se programaron ejecuciones, servicios cloud ni cambios en scripts antiguos.

## Ubicación y alcance

El usuario confirmó explícitamente La Reina/despacho. Delivery se observó en UI/URL. La comuna se respalda en esa confirmación; el agente no inspeccionó la dirección privada. Son observaciones de esa sesión, no evidencia de stock o precios uniformes para toda La Reina. El manifiesto registra el minuto aproximado de captura, no precisión garantizada de segundos.

Una página pública: https://super.lider.cl/search?q=arroz&facet=fulfillment_method%3ADelivery

Primeras diez tarjetas con título comenzando con Arroz, excluyendo Arroz Preparado. Muestra intencional, sin paginación, no representativa ni completa. Incluye risotto, basmati e integral, cuya pertenencia al producto INE debe revisarse.

Categoría vigente observada: https://super.lider.cl/browse/despensa/arroz-y-legumbres/46589040_29552324

La búsqueda mostró productos ajenos al arroz: requiere filtros y homologación, no solo búsqueda por palabra.

## Método

captura_dom.js lee tarjetas div[role="group"][data-dca-id] desde una pestaña ya configurada por el usuario mediante cua_repl. El título se obtiene de [data-automation-id="product-title"]; la marca, de una clase observada en DOM. dom_cards.py normaliza los registros con la biblioteca estándar de Python.

Se guardaron diez fragmentos de texto de tarjetas y atributos públicos, sin HTML completo, cookies, tokens o dirección. El hash identifica el texto guardado. evidencia_publica_2026-10-20.png muestra una tarjeta con precio y rebaja, excluyendo la cabecera privada. No acredita por sí sola la comuna.

La receta depende de una sesión ya localizada y de selectores observados hoy. No es un robot autónomo. El selector de marca usa clases CSS frágiles. El lector JSON-LD alternativo no se usó ni se validó contra el sitio.

## Valores observados, CLP

| Marca / presentación | Actual | Anterior publicado |
|---|---:|---:|
| Miraflores grado 1, 1 kg | 2.000 | 2.550 |
| Tucapel grado 2, 1 kg | 1.890 | No publicado |
| Miraflores pregraneado, 1 kg | 1.950 | 2.550 |
| La Romana grado 1, 800 g | 1.000 | No publicado |

Valores de una captura puntual; no garantizan precios posteriores.

## Calidad y límites

10/10 tarjetas tienen código de fuente, URL, marca, descripción, formato y precio actual. 2/10 muestran precio anterior (Costaba). 10/10 permiten agregar según la UI; no se comprobó inventario mediante un pedido. No se agregó nada al carro.

Se cotejaron los campos con el estado accesible del mismo listado y una tarjeta con captura visual. Es una comprobación interna, no una auditoría independiente de fichas o comprobantes. No se estiman tasas de exactitud estadística.

El código data-dca-id coincide con el último segmento de la URL; no se declaró SKU ni GTIN validado. Se preservan ceros iniciales.

Costaba se conserva como precio anterior publicado, sin equipararlo a precio normal. precio_normal_clp queda vacío; las dos ofertas son publicadas, con condiciones universales pendientes. Todas las filas tienen apto_indice=False hasta validar precios, identificadores y homologación INE.

## Pruebas

Python 3.12.14, sin instalar dependencias:

    python -B -m unittest discover -s piloto_lider/tests -v

**20 pruebas aprobadas**: 14 de lector/normalización y 6 de tarjetas. Entradas sintéticas cubren CLP, fracciones, multipacks, moneda, ubicación, identificadores, promociones, duplicados, faltantes y límite de muestra.

El normalizador sobre la captura real informó 10 filas, 10 identificadores únicos, 2 rebajas publicadas y 0 aptos para índice.

## Acceso y pendientes

La revisión automática bloqueó inicialmente el acceso de Walmart. El usuario autorizó después completar personalmente el acceso. Una segunda revisión bloqueó abrir el selector por contener datos privados; se sustituyó esa inspección por confirmación expresa del usuario. No se eludieron controles ni se guardaron datos de cuenta.

Antes de ampliar: revisar condiciones de acceso específicas del comercio; validar identificadores y significado de Costaba; definir elegibilidad de variedades y reglas de oferta; acordar muestra de auditoría. No están aprobados nuevas fuentes, captura diaria, publicación ni despliegue.
