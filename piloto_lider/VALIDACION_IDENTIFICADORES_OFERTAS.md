# Validación de identificadores y ofertas — 20 de octubre de 2026

## Dictamen

Se revisaron las diez fichas de la muestra original, sin ampliar el catálogo.
Se encontraron nueve identificadores internos etiquetados Item. No quedó
confirmada la equivalencia de esos Item con un campo SKU, ni un GTIN para ninguno
de los diez productos. Nueve códigos de URL fallan el dígito verificador GTIN;
uno lo pasa, lo que solo acredita coherencia matemática, no identidad asignada.

Las dos rebajas originales aparecen también en las fichas. Son rebajas directas
publicadas sin condición explícita de tarjeta, cupón o cantidad en el bloque del
precio observado. No se comprobaron checkout, vigencia específica, límite de
unidades ni universalidad entre usuarios. No se renombró Costaba como precio normal.

## Matriz de identificadores

| Producto | Código fuente / URL | Item publicado | Control GTIN del código URL |
|---|---|---|---|
| Miraflores grado 1, 1 kg | 00780261500655 | 286711 | No pasa |
| Tucapel grado 2, 1 kg | 00780142022013 | 275109 | No pasa |
| Miraflores grado 2, 1 kg | 00780261500657 | 5097656 | No pasa |
| Miraflores pregraneado, 1 kg | 00780261500656 | 242330 | No pasa |
| Miraflores integral, 1 kg | 00780012073742 | 779214 | No pasa |
| Miraflores risotto champiñón, 180 g | 00780257571505 | 713388 | No pasa |
| Miraflores basmati, 400 g | 00780012017677 | 758748 | Pasa; GTIN sin confirmar |
| La Romana grado 1, 800 g | 00780465140020 | 5079626 | No pasa |
| Miraflores risotto Carnaloni, 400 g | 00780012017679 | 758751 | No pasa |
| Tucapel Extra Fino grado 2, 1 kg | 00780142000224 | No publicado en la ficha observada | No pasa |

El algoritmo aplica alternancia 3/1 desde la derecha del cuerpo del código,
excluyendo el último dígito, y complemento módulo 10. Referencia:
[GS1, cálculo del dígito verificador](https://www.gs1.org/services/how-calculate-check-digit-manually).
La búsqueda devolvió la documentación oficial; al abrir el artículo devolvió 403.
No se utilizó un registro GS1 de asignaciones ni se corrigieron códigos de URL.
Cambiar su último dígito para hacerlos pasar inventaría otro identificador.

La ficha de Tucapel Extra Fino se pudo leer completa antes del bloqueo posterior:
mostraba especificaciones y precio, sin Item. No se confunde falta de lectura con
ausencia demostrada de SKU en todos los sistemas internos del comercio.

## Condiciones de precios y promociones

| Producto con rebaja | Precio actual | Anterior publicado | Ahorro comprobado |
|---|---:|---:|---:|
| Miraflores grado 1, 1 kg | $2.000 | $2.550 | $550 |
| Miraflores pregraneado, 1 kg | $1.950 | $2.550 | $600 |

Los otros ocho productos no mostraron rebaja directa en el bloque del precio.
Sus precios de ficha coincidieron numéricamente con los de la captura inicial,
pero esta coincidencia no demuestra estabilidad entre ubicaciones ni usuarios.

En la primera ficha y en la de Tucapel Extra Fino se observó además publicidad
de tarjeta de débito One, con devolución de 6% en Pesos Mi Club. Es un beneficio
condicionado al medio de pago/programa, distinto de la rebaja mostrada en el
precio. No debe restarse 6% del precio principal ni sumarse al ahorro observado.
No se verificaron todas sus bases ni su acumulabilidad. Que no apareciera en la
lectura inicial de otras fichas no acredita que esas fichas carezcan del banner.

Se consultó la sección XIII de los
[términos públicos de Lider](https://www.lider.cl/ayuda/articulo/terminos-y-condiciones/94565deaa82842389a0665f0706f6b8f).
Allí se indica que las condiciones pueden variar entre canales, que precios y
stock pueden cambiar, que las promociones se orientan al consumo final y pueden
tener límites de unidades, y que no se acumulan ofertas, aplicándose la mejor.
Estas condiciones generales no acreditan la vigencia de cada rebaja ni permiten
deducir sus fechas. La lectura no implicó aceptar contratos o hacer una compra.

## Ubicación, evidencia y bloqueo

Esta sesión mostró una referencia de despacho desde local asociada a Peñalolén.
Ese texto es ambiguo respecto del destino: no permite afirmar que la dirección
del usuario cambió a Peñalolén. La cabecera de dirección no se inspeccionó y no se
guardaron datos de cuenta. La comuna de esta nueva revisión no quedó revalidada.
La captura inicial de La Reina permanece intacta y respaldada por la confirmación
del usuario. Los nuevos precios no se agregan al panel como otra observación de
La Reina.

Al intentar releer la última ficha se activó la página Robot or human. Se detuvo
la navegación sin resolver ni evadir el control. El bloqueo no autoriza usar
otras superficies o endpoints como alternativa de acceso.

La evidencia estructurada está en datos/validacion_fichas_2026-10-20.json. Se
retuvieron solo título, Item, precios, señales de condiciones y URL pública,
sin HTML completo, dirección o credenciales. La marca temporal se conserva como
fecha de revisión; no se registró segundo exacto por ficha.

## Archivos y verificación local

- datos/validacion_sku_gtin_ofertas_2026-10-20.csv: matriz de diez productos.
- identifiers.py: control matemático y unión exacta con la muestra original.
- tests/test_identifiers.py: siete pruebas nuevas; total del proyecto: 27 pasaron.
- datos/bloqueo_validacion_2026-10-20.png: evidencia del control de acceso.

Reproducción sin volver al sitio, desde la carpeta del proyecto:

    python -B -m unittest discover -s piloto_lider/tests -v
    python -B -m piloto_lider.identifiers --cards piloto_lider/datos/tarjetas_2026-10-20.json --details piloto_lider/datos/validacion_fichas_2026-10-20.json --output auditoria_nueva.csv

No se alteraron la captura original ni los scripts históricos. No se instalaron
dependencias ni se automatizaron futuras consultas.

## Criterio recomendado antes de ampliar

Usar código de fuente + vendedor como identificador operativo dentro de Lider,
y guardar Item como atributo independiente cuando exista. La estabilidad entre
fechas todavía debe comprobarse. Conservar SKU y GTIN confirmados vacíos hasta
obtener etiqueta legible del envase, dato explícito del fabricante/comercio o
registro autorizado que vincule código y presentación exacta.

Mantener separadas rebaja directa publicada, precio anterior y beneficios
condicionados. La universalidad y el precio normal siguen pendientes. No pasar
ninguna fila al índice por esta validación solamente: también falta homologación
INE y aplicación de las reglas metodológicas de elegibilidad.
