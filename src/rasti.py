# -*- coding: utf-8 -*-
# Copyright 2015 - Pedro Boliche <bolichep@gmail.com>
# Copyright 2026 - Ricardo Villar <rvillarbravo@gmail.com>
# Copyleft 2026 - Ricardo Villar (migración a Python 3.11 y GTK3)
#
# License: GPLv3 (see http://www.gnu.org/licenses/gpl.html)
"""
Carga dinámicamente todos los módulos ubicados en el directorio
plugins. La importación de cada módulo ejecuta su código de
inicialización.
"""

from pathlib import Path
import importlib.util

PLUGINS_PATH = Path(__file__).resolve().parent / "plugins"


def load():
    #Carga e inicializa todos los plugins disponibles.

    for plugin in sorted(PLUGINS_PATH.glob("*.py")):
        if plugin.name == "__init__.py":
            continue
        spec = importlib.util.spec_from_file_location(
            plugin.stem,
            plugin,)

        if spec is None or spec.loader is None:
            continue

        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        
        
if __name__ == "__main__":
    load()
