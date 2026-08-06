# Huayra About

Aplicación gráfica para mostrar información del sistema en Huayra GNU/Linux 6.5.

Huayra About reúne información relevante del sistema en una interfaz gráfica basada en GTK y permite generar un informe en texto plano para copiar al portapapeles o visualizar desde la terminal, facilitando tareas de soporte técnico y diagnóstico.

El proyecto fue iniciado en 2015 por Pedro Boliche y contó posteriormente con aportes de Ignacio Juan Martín Benedetti, Diego Accorinti, Fernando Toledo, Matías De Lellis y otros colaboradores de la comunidad Huayra. Esta versión moderniza la aplicación para Python 3.11 y GTK3, preservando su estructura y funcionamiento originales.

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

## Captura de pantalla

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
#git clone https://github.com/rvillarbravo/huayra-about.git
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
