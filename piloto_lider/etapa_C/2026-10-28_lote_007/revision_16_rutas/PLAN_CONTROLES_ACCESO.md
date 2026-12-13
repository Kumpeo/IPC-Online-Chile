# Acceso y automatizacion de Lider - propuesta, no implementada

Fecha: 28-10-2026. El control reaparecio en una sesion ya desbloqueada. No hay evidencia que permita garantizar descarga totalmente desatendida con este acceso.

## Flujo propuesto

1. Una navegacion activa por comercio. Verificar categoria, filtros publicos y contexto; conservar la sesion normal del navegador sin extraer credenciales, cookies o tokens.
2. Guardar cada pagina como checkpoint: version de catalogo, ruta original y actual, vendedor o filtro acreditado, pagina, momento, tarjetas, precios y evidencia. Deduplicar observaciones sin tratar codigo de URL como GTIN.
3. Validar carga y contador; URL no encontrada, contador abierto o taxonomia distinta generan incidencias. Navegar solo enlaces publicados. No declarar cierre por alcanzar ultima pagina.
4. Ante Robot o humano o Antes de continuar: guardar avance, detener consultas al comercio y dejar una solicitud de intervencion manual. No insistir en otras rutas para sortearlo.
5. Tras confirmacion humana: releer pagina interrumpida, verificar desaparicion del control y persistencia del filtro/categoria. Retomar sin repetir rutas cerradas salvo cambio acreditado.
6. Para fallos transitorios, intentos limitados y pausas crecientes, respetando indicaciones del servicio. No existe una frecuencia que garantice ausencia de controles; debe probarse dentro de un alcance autorizado.
7. Registrar corridas incompletas. Un bloqueo nunca se convierte en catalogo vacio ni reemplaza un precio anterior por un faltante.

Herramientas gratuitas posibles para un desarrollo posterior: Playwright para navegador, SQLite para eventos y checkpoints, logging de Python y JSON/CSV para evidencia. No se instalaron ni se desarrollaron modulos en esta revision.

## Pruebas antes de automatizar

- Control detectado sin almacenar su pantalla como producto.
- Corte a mitad de pagina: reanudacion sin perdida ni duplicacion.
- Cambio de URL/taxonomia: incidencia y correspondencia pendiente.
- PUM con 100gr, 100ml, EA o MR: literal conservado; conversion pendiente.
- Vendedores distintos: ofertas separadas y alcance acreditado.
- Ubicacion no comprobada: contexto declarado, sin retroasignarlo a historicos.

## Automatizacion desatendida

La via viable con el acceso actual es captura reanudable con intervencion manual cuando el sitio la exija. Para eliminar esa dependencia, consultar por un feed, exportacion o API que Lider autorice para este uso. Su disponibilidad no esta confirmada; no se envio ninguna solicitud.

No se proponen evasiones del control, suplantacion de huellas, rotacion de identidades ni servicios de resolucion. Resolver el control una vez no garantiza que no reaparezca. Este documento no crea tareas diarias ni automaciones.
