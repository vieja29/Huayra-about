# TODO

Mejoras previstas para futuras versiones de Huayra About.

## Refactorización

- [ ] Evitar llamadas repetidas a `lsblk` en `06hdparticiones.py`, reutilizando la información obtenida.
- [ ] Evitar consultar dos veces la IP local y la IP pública en `07wifi.py`.
- [ ] Reemplazar `subprocess.Popen()` por `subprocess.run()` donde sea posible.
- [ ] Eliminar el uso de `shell=True` en `07wifi.py`.
- [ ] Homogeneizar todos los plugins para que implementen la misma interfaz (`Info.label()`, `Info.text()`, etc.).
- [ ] Revisar el manejo de excepciones en todos los plugins.
- [ ] Agregar anotaciones de tipos (*type hints*) a los módulos principales.
- [ ] Cargar la imagen de fondo una única vez y reutilizar el `Pixbuf` en lugar de volver a leer el archivo SVG en cada repintado de la ventana.

## Funcionalidad

- [ ] Mostrar el tipo de almacenamiento (SSD, HDD, NVMe, USB) utilizando `lsblk`.
- [ ] Detectar interfaces de red mediante `ip` o `/sys/class/net` en lugar de depender únicamente de `lspci`.
- [ ] Mostrar información de IPv6 cuando esté disponible.
- [ ] Incorporar detección de GPU.
- [ ] Reescribir `03cpu_mem.py` utilizando la misma estructura `class Info` que el resto de los plugins.
- [ ] Incorporar `os_release.sh` para restaurar `/etc/os-release` de Huayra cuando una actualización de Debian sobrescriba la identificación de la distribución.

## Interfaz

- [ ] Revisar y migrar a las imágenes de **huayra-about-2**.
- [ ] Revisar la consistencia de los *tooltips* en toda la aplicación.
- [ ] Mejorar la adaptación a distintos tamaños de pantalla.
- [ ] Evaluar la migración a GTK4.
- [ ] Sustituir `Gtk.Fixed` por `Gtk.Grid` o `Gtk.Box` para obtener una interfaz adaptable.

## Integración con el escritorio

- [ ] Evaluar una alternativa a la categoría `Huayra` del archivo `.desktop` que permita mantener la integración con el menú de Huayra sin generar advertencias de `lintian`.
- [ ] Investigar si existe un archivo `.menu` o un mecanismo específico de Huayra para clasificar aplicaciones sin utilizar categorías no estándar.

## Empaquetado Debian

- [ ] Actualizar `Standards-Version` cuando el paquete se adapte a una versión más reciente de Debian Policy.
- [ ] Revisar periódicamente el paquete con `lintian` para detectar nuevas recomendaciones de empaquetado.

## Documentación

- [ ] Documentar la API utilizada por los plugins.
- [ ] Describir la arquitectura basada en plugins en el README.
- [ ] Mantener actualizado `CHANGELOG.md` junto con `debian/changelog`.
