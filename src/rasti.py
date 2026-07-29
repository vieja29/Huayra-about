# Copyright 2015 - Pedro Boliche <bolichep@gmail.com>
# Copyright 2026 - Ricardo Villar <rvillarbravo@gmail.com>
#
# Proyecto: Huayra About
# Modernización para Python 3.11 y GTK3
#
# License: GPLv3 (see http://www.gnu.org/licenses/gpl.html)
# -*- coding: utf-8 -*-

"""Carga dinámica de plugins."""

from pathlib import Path
import importlib.util

PLUGINSPATH = Path(__file__).resolve().parent / "plugins"


def load():
    """Carga todos los plugins del directorio plugins."""

    for plugin in sorted(PLUGINSPATH.glob("*.py")):
        if plugin.name == "__init__.py":
            continue
        print(f"Cargando: {plugin.name}")
        spec = importlib.util.spec_from_file_location(
            plugin.stem,
            plugin,)

        if spec is None or spec.loader is None:
            continue

        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
