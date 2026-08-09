

# Huayra About

Aplicación gráfica para mostrar información del sistema en Huayra GNU/Linux 6.5.

Huayra About reúne información relevante del sistema en una interfaz gráfica basada en GTK y permite generar un informe en texto plano para copiar al portapapeles o visualizar desde la terminal, facilitando tareas de soporte técnico y diagnóstico.

El proyecto fue iniciado en 2015 por Pedro Boliche y contó posteriormente con aportes de Ignacio Juan Martín Benedetti, Diego Accorinti, Fernando Toledo, Matías De Lellis y otros colaboradores de la comunidad Huayra. Esta versión moderniza la aplicación para Python 3.11 y GTK3, preservando su estructura y funcionamiento originales.

## Proyecto original

Huayra About fue desarrollado originalmente para el proyecto
Huayra GNU/Linux.

Repositorio oficial:

https://github.com/HuayraLinux/huayra-about

Este repositorio contiene una versión modernizada de Huayra About,actualizada a Python 3.11 y GTK3, junto con mejoras en el
empaquetado, documentación y compatibilidad con versiones actuales de Huayra y Debian.

## Características

- Información de la versión de Huayra y Debian.
- Arquitectura del sistema (BIOS o UEFI).
- Memoria RAM instalada.
- Modelo del procesador.
- Versión del kernel.
- Discos instalados (SSD/HDD y capacidad).
- Información de las placas de red.
- Dirección IP local y pública.
- Enlace al sitio oficial de Huayra.
- Salida en modo gráfico o texto.

## Herramienta `os_release.sh`

El proyecto incluye el script `os_release.sh`, una herramienta destinada a restaurar la identificación de **Huayra GNU/Linux** en `/etc/os-release` cuando una actualización de la distribución base Debian reemplaza esa información.

El script verifica que el sistema corresponda a Huayra, comprueba el contenido del archivo descargado y utiliza `dpkg-divert` para preservar el archivo original de Debian antes de instalar la información correspondiente a Huayra.

Actualmente se encuentra como herramienta independiente y su integración con el paquete `huayra-about` queda prevista para una versión futura.

### Uso

Dar permisos de ejecución al script:

```bash
chmod +x os_release.sh
```

Ejecutarlo:

```bash
./os_release.sh
```

El script solicitará privilegios mediante `sudo` cuando sean necesarios.

Antes de modificar `/etc/os-release`, el script verifica que exista un repositorio de Huayra, que el archivo descargado sea válido y que corresponda a Huayra GNU/Linux.

El archivo original proporcionado por Debian se conserva mediante `dpkg-divert` como:

```text
/etc/os-release.debian
```



## Captura de pantalla de Huayra-about

![](src/media/screenshot.png)

## Dependencias

- Python 3.11 o superior
- GTK 3 (PyGObject)
- python3-apt
- pciutils
- util-linux
- wget

En sistemas basados en Debian o Huayra, las dependencias pueden instalarse mediante el gestor de paquetes.

## Obtener el código fuente

```bash
git clone https://github.com/vieja29/Huayra-about.git           
cd huayra-about
```

## Ejecución

Modo gráfico:

```bash
python3 src/huayra-about.py
```

Modo texto:

```bash
python3 src/huayra-about.py --tty
```

También puede consultarse la ayuda:

```bash
python3 src/huayra-about.py --help
```

## Construcción del paquete Debian

Actualizar el registro de cambios del paquete:

```bash
dch --increment
```

Construir el paquete:

```bash
debuild -us -uc -I
```

## Licencia

Este proyecto se distribuye bajo los términos de la licencia GNU General Public License v3 (GPLv3).

## Autores

Proyecto original:

- Pedro Boliche
- Ignacio Juan Martín Benedetti

Contribuciones posteriores:

- Diego Accorinti
- Fernando Toledo
- Matías De Lellis
- Ricardo Villar
