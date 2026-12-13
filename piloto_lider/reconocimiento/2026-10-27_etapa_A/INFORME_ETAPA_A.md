# Etapa A: reconocimiento del menú y acceso de Lider

Fecha: 27 de octubre de 2026. Alcance autorizado: reconocer categorías/subcategorías y verificar acceso; objetivo La Reina/despacho. No se ejecutó descarga masiva, prueba B, recorrido de listados, captura de SKU/precios ni programación.

## Resultado

La portada https://super.lider.cl/ abrió sin control humano. Se inspeccionaron las 30 entradas principales del menú. En 27 se obtuvo un submenú: 160 grupos y 1.008 enlaces de navegación, de los que 854 son enlaces de submenú, 129 agregados «Revisar todo» y 25 «Ir a la categoría». Son enlaces y agrupaciones, no SKU ni 1.008 subcategorías terminales certificadas. Los destinos no se abrieron; pueden conducir a listados, contenidos, búsquedas u otros canales. La taxonomía puede tener solapamientos y niveles adicionales no expuestos aquí.

Tres entradas —Soy Pyme, Salud y Estilos De Vida y Campañas— no mostraron submenú en las expansiones observadas. Se conservan pendientes: esto no demuestra que no tengan contenidos o productos. No se inventan URLs de destino.

## Contexto y acceso

La página inicialmente mostró «Elige un modo de entrega» y ubicación predeterminada Vitacura; no se trató como selección del usuario ni se recogieron productos de ese contexto. El inventario es de navegación pública provisional, no catálogo de disponibilidad de La Reina.

Se abrió el selector de entrega, se seleccionó Despacho a Domicilio y se activó Agregar dirección para identificar el requisito de localización. Tras cargar la sesión, apareció Despacho a Domicilio con una dirección guardada. No se escribieron credenciales, no se guardaron datos de cuenta/dirección y no se inspeccionó la dirección detallada para atribuirle una comuna. La confirmación actual de La Reina se solicitó al usuario; permanece pendiente al elaborar esta acta. Las confirmaciones antiguas no se heredan automáticamente a esta nueva sesión.

Sin controles humanos observados en esta etapa. Acceso a portada y menú comprobado; acceso a todos los listados, fichas, paginación, cantidad de productos y condiciones técnicas de una descarga amplia no comprobados. No se usaron endpoints ni superficies alternativas.

## Inventario de ramas

| Entrada del menú | Grupos observados | Enlaces observados | Estado |
|---|---:|---:|---|
| Despensa | 8 | 49 | Submenú obtenido |
| Belleza | 7 | 34 | Submenú obtenido |
| Higiene y Cuidado Personal | 6 | 29 | Submenú obtenido |
| Mascotas | 4 | 19 | Submenú obtenido |
| Tecno y Electro | 2 | 15 | Submenú obtenido |
| Marcas Propias | 16 | 111 | Submenú obtenido |
| Marcas Americanas | 9 | 64 | Submenú obtenido |
| La Boti | 9 | 58 | Submenú obtenido |
| Carnes y Pescados | 7 | 45 | Submenú obtenido |
| Frutas y Verduras | 3 | 32 | Submenú obtenido |
| Bebidas y Snacks | 6 | 36 | Submenú obtenido |
| Lácteos, Fiambrería y Huevos | 10 | 78 | Submenú obtenido |
| Panadería y Pastelería | 4 | 43 | Submenú obtenido |
| Congelados | 4 | 22 | Submenú obtenido |
| Desayunos y Dulces | 6 | 40 | Submenú obtenido |
| Limpieza y Aseo | 10 | 68 | Submenú obtenido |
| Mundo Bebé y Juguetería | 6 | 41 | Submenú obtenido |
| Chocolates | 2 | 11 | Submenú obtenido |
| Colaciones | 6 | 30 | Submenú obtenido |
| Platos Preparados | 6 | 25 | Submenú obtenido |
| Hogar | 7 | 48 | Submenú obtenido |
| Parrillas y Jardín | 5 | 20 | Submenú obtenido |
| Deporte y Aire Libre | 2 | 9 | Submenú obtenido |
| Librería y Cumpleaños | 5 | 38 | Submenú obtenido |
| Ferretería | 6 | 22 | Submenú obtenido |
| Automóvil | 3 | 11 | Submenú obtenido |
| Vestuario | 1 | 10 | Submenú obtenido |
| Soy Pyme | 0 | 0 | Pendiente; sin submenú obtenido |
| Salud y Estilos De Vida | 0 | 0 | Pendiente; sin submenú obtenido |
| Campañas | 0 | 0 | Pendiente; sin submenú obtenido |

## Hallazgos de estructura

El menú mezcla familias de productos con selecciones transversales por marca, campaña y uso. Conservar todas las relaciones originales; Marcas Propias, Marcas Americanas o agrupaciones por uso no se interpretan como familias mutuamente excluyentes. Los nombres de grupos pueden repetirse bajo distintas entradas. Separar rutas de navegación, productos únicos y ofertas.

Ejemplo observado: Despensa → Arroz y Legumbres → Arroz; aparecen también Arroz Integral, Arroz Preparado, Legumbres y Semillas y Cereales. Los enlaces exactos están en el inventario. En esta etapa no se abre ninguna de esas rutas para descargar productos.

## Entregables y límites

- `menus_publicos.json`: texto público del menú por rama y hora UTC, excluyendo cabecera de cuenta y dirección.
- `rutas_menu.csv` y `rutas_menu.json`: enlaces con entrada, grupo, etiqueta, tipo y URL.
- `resumen_conteos.json`: conteos por entrada, incluyendo pendientes.
- `estado_etapa_A.json`: estado de acceso y contexto.

Inventario de menú levantado; cierre de contexto La Reina pendiente de confirmación del usuario. No declarar completa la validación de acceso geográfico ni la cobertura del catálogo. El inventario deberá contrastarse bajo el contexto confirmado antes de utilizarlo como marco de descarga.

## Propuesta concreta para etapa B, aún sin ejecutar

Una vez validado La Reina/despacho, probar tres rutas ya observadas y contrastantes: Despensa → Arroz y Legumbres → Arroz; Limpieza y Aseo (elegir una ruta del inventario con formato líquido/pack); Frutas y Verduras (elegir una ruta con venta por peso). La selección de las dos últimas será por URL realmente registrada y contexto disponible, no por rutas inventadas. Límite del plan: dos páginas/tandas por subcategoría y diez fichas únicas en total. Comprobar paginación, etiquetas normal/promocional/actual, medidas, duplicados y esfuerzo. Una sola sesión y navegación secuencial, sin promesa de tasa o duración antes de medir.

Las etapas B–D requieren autorización separada; esta acta no las inicia. No se estima cantidad total de SKU ni tiempo de descarga masiva a partir del número de enlaces.
