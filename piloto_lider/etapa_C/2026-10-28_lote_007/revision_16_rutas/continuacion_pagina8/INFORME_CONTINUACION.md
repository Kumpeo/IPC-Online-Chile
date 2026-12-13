# Continuacion desde pagina 8 y Pasta Dental - 28-10-2026

Se recupero pagina 8 de Cuidado bucal. Su pagina 9, enlazada por la web, mostro No pudimos encontrar ninguna coincidencia con el filtro Lider; no se interpreto como catalogo vacio ni se cerro cobertura.

Se obtuvo la nueva ruta de Pasta dental mediante el filtro Departamento y se recorrieron paginas 1 a 4. El contador cambio de 145 a 142. Luego se obtuvo la ruta Cepillo dental desde Departamento, se aplico de nuevo Vendido por Lider y se guardaron paginas 1 y 2. Al abrir pagina 3 aparecio **Robot or human?**, con redireccion /blocked. Se detuvo el acceso; las lecturas de bloqueo se excluyen de productos y permanecen en evidencia bruta. La comprobacion anterior de bloqueo en español no reconocio esa variante en la funcion, pero la inspeccion posterior la detecto y no se navego ninguna ruta adicional.

Resultado de esta continuacion: 230 codigos fuente unicos observados en 242 eventos codigo-ruta; **36 codigos nuevos**, consolidado derivado **8.718 codigos unicos**. No son SKU/GTIN confirmados ni observaciones aceptadas para el calculo IPW.

| Ruta vigente | Codigos acumulados | Ultimo contador | Estado |
|---|---:|---:|---|
| Cuidado bucal | 271 | 353 | Parcial |
| Pasta dental | 122 | 142 | Parcial |
| Cepillo dental | 80 | 140 | Parcial |

Las 16 rutas siguen abiertas. Pasta dental tiene lecturas hasta pagina 4, pero no iguala el contador; no se declara completada por llegar a la ultima pagina. Cuidado bucal mantiene incidencia por pagina 9 sin coincidencias y Cepillo dental queda interrumpido. Enjuague y el resto, incluido Lentes de descanso, siguen pendientes. No se han acreditado nuevos accesos individuales a esos pendientes.

Peñalolén/despacho se conserva como referencia declarada. Al navegar a Cepillo dental, la interfaz mostro la etiqueta La Reina; se registra discrepancia de contexto sin asumir que identifica la comuna efectiva de despacho, sin cambiar direccion y sin registrar datos precisos. No se retroasigna ubicacion a historicos.

Se preservan precios finales con IVA incluido por criterio del proyecto, actual, promocional etiquetado Rebaja y anterior Costaba. Costaba no se convierte en precio normal confirmado. Fechas promocionales nulas si no publicadas; PUM literal, sin conversiones automaticas. Precio del indice: nulo.

observaciones_continuacion.csv/json remite por indice a lecturas_tarjetas.json. productos_consolidados.csv/json es la nueva vista derivada desde los 8.682 codigos anteriores; los archivos previos no se reescriben. pertenencias_consolidadas conserva relaciones anteriores y agrega rutas vigentes sin inferir subcategoria a partir del titulo. cobertura_revision.csv/json contiene diferencias y los dos contadores de Pasta dental. La cola global conserva las 564 entradas e incidencias. Las once huellas historicas siguen coincidentes; ver verificacion_local.json.

## Punto de reanudacion

Pestaña integrada 2: control al abrir Cepillo dental pagina 3 con Vendido por Lider. Tras intervencion manual, comprobar que vuelve a la ruta prevista y que conserva filtro, continuar pagina 3 y enlaces siguientes, y luego las restantes rutas autorizadas. Reconocer tanto Robot or human? como Robot o humano y la ruta /blocked. No seguir navegando tras detectar el control.

La preferencia operativa es continuar automaticamente dentro del alcance autorizado y avisar ante controles humanos. No se programaron capturas diarias ni se implementaron evasiones.
