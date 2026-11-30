# Registro, roles y reportes

## Entrar con otro rol

No se elige el rol en el login. Administración crea la cuenta en **Administración → Nuevo Usuario**, asigna rol y permisos y entrega sus credenciales por un medio privado. Para entrar con ella se cierra la sesión actual y se utiliza su correo y contraseña. El rol se reconoce automáticamente.

- ADMIN administra usuarios, factores y módulos y consulta los reportes existentes.
- OFICINA usa los módulos permitidos y necesita ANALITICA para indicadores y PDF.
- REPARTIDOR debe estar vinculado a un conductor; consulta entregas en web y registra la operación en la aplicación móvil.
- CLIENTE consulta pedidos vinculados a su cuenta y edita preferencias antes del reparto; registra pedidos desde la aplicación móvil.

Antes de vencer la sesión aparece un aviso con **Extender sesión**. Ese botón renueva una sesión todavía válida por ocho horas, sin cambiar permisos; la aplicación no la renueva automáticamente. Si ya venció, aparece un diálogo para identificarse de nuevo. Al usar la misma cuenta y rol se recupera el formulario que permanecía abierto en memoria. Al cambiar de cuenta/rol o recargar la página, ese borrador no se conserva. Un fallo de conexión mantiene los datos y permite reintentar; no debe confundirse con una contraseña incorrecta.

Debe quedar al menos un administrador activo. Antes de bloquear, eliminar o cambiar el rol del último administrador, crea o activa otra cuenta administradora. El servidor rechaza la operación si dejaría el sistema sin administración.

## Recorrido de registro a reporte

1. Registrar vehículo disponible y conductor con licencia vigente.
2. Configurar precios y factores ambientales antes de comenzar las operaciones.
3. Registrar el pedido con carga, coordenadas y horario. Vincular su cuenta de cliente cuando corresponda.
4. En Rutas y Despacho pulsar Optimizar Rutas del Día y revisar cualquier pedido sin asignar.
5. Iniciar el reparto: ASIGNADO → EN_TRANSITO → ENTREGADO o NO_ENTREGADO. La ruta debe estar programada para hoy en Lima.
6. Reoptimizar ante incidencias, conservando las entregas ya resueltas.
7. Confirmar regreso al depósito para completar la ruta.
8. En Sostenibilidad seleccionar las fechas de operación, actualizar indicadores, generar PDF y descargarlo cuando esté LISTO. También se puede usar **Leer reporte accesible** para consultar sus datos históricos en pantalla.

Las preferencias se pueden editar antes del reparto. Se bloquean durante el tránsito y después del cierre del pedido (entregado, no entregado o cancelado). Actualizar la lista también actualiza el estado del formulario abierto.

Los listados de vehículos, conductores, usuarios y clientes recuperan las páginas del servidor antes de aplicar la paginación de la pantalla. No se limitan a los primeros 12 registros.

## Conservación y acceso

Los registros y PDF se conservan en la base de datos del servidor. Cerrar el navegador no los elimina. Los reportes no son públicos para todas las cuentas: oficina lista los propios y administración puede consultar los existentes. Cliente y repartidor no acceden a reportes globales.

**Leer reporte accesible** presenta la misma instantánea con la que se generó el PDF, incluidas las condiciones históricas. Cambiar los factores actuales no modifica un reporte guardado. El panel se desplaza para leerlo completo; se cierra con su botón o Escape y devuelve el foco al botón de apertura.

En Sostenibilidad, **Pausar actualización automática** detiene los refrescos periódicos mientras se leen los indicadores. **Actualizar indicadores** permite una consulta manual; **Reanudar actualización automática** vuelve a activar los refrescos.

## Navegar con teclado y consultar mapas

Usar Tab/Shift+Tab para cambiar de control y Enter/Espacio para activar botones. **Saltar al contenido principal** evita recorrer el menú completo. **Buscar un módulo** permite localizar las pantallas disponibles para la cuenta. Los diálogos retienen el foco y se cierran con Escape.

En el mapa de clientes, los marcadores tienen el nombre del cliente y se seleccionan con Enter/Espacio. En Rutas, el itinerario permite leer las paradas sin manipular el mapa. **Zonas de riesgo e incidencias: descripción textual** muestra sus avisos. Reoptimizar ofrece entrada de posición y área por coordenadas como alternativa al mapa; se validan los rangos antes de enviar.

CO₂ se expresa en kg de emisiones estimadas; el costo se expresa en PEN. Un eléctrico tiene cero emisiones directas de combustión. Cuando faltan factores históricos el costo se muestra no configurado. La configuración académica usa valores simulados identificados; no son tarifas ni emisiones físicas verificadas. Los nuevos factores no modifican retroactivamente una ruta con instantánea histórica.

## Verificación funcional

Se comprobó el recorrido publicado con registros identificados como prueba: creación, planificación, reoptimización, entrega, regreso, resumen y descarga privada PDF. También se comprobó persistencia desde otra conexión. Las comprobaciones técnicas no sustituyen aceptación de usuarios ni medición física del impacto ambiental.

[← Volver al README](../README.md)
