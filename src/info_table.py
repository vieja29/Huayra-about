# -*- coding: utf-8 -*-
# Copyright 2015 - Pedro Boliche <bolichep@gmail.com>
# Copyright 2026 - Ricardo Villar <rvillarbravo@gmail.com>
# Copyleft 2026 - Ricardo Villar (migración a Python 3.11 y GTK3)
#
# License: GPLv3 (see http://www.gnu.org/licenses/gpl.html)

import gi

gi.require_version("Gtk", "3.0")

from gi.repository import Gtk

# Tabla
table = Gtk.Grid()
table.set_column_spacing(10)
table.set_row_spacing(10)

table_row = 0

# Salida CLI
info_version = Gtk.Label()
salida_cli = ""


def add_row_to_table(label_label, label_text, row, tooltip="", destino="both"):
    #'row' se conserva por compatibilidad; la posición la administra table_row.
    global table_row
    global salida_cli

    if destino in ("both", "gui"):

        label = Gtk.Label()
        label.set_xalign(1.0)
        label.set_markup(label_label)
        label.set_tooltip_text(tooltip)
        
        text = Gtk.Label()
        text.set_xalign(0.0)
        text.set_markup(label_text)
        text.set_tooltip_text(tooltip)

        table.attach(label, 0, table_row,1 , 1)
        table.attach(text, 1, table_row, 1, 1)

        table_row += 1

    if destino in ("both", "cli"):
        salida_cli += f"{label_label}: {label_text}\n"


def solo_texto():
    info_version.set_markup(salida_cli)
    return info_version.get_text()

#rint __name__
