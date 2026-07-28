# Copyright 2015 - Pedro Boliche <bolichep@gmail.com>
# Copyright 2026 - Ricardo Villar <rvillarbravo@gmail.com>
#
# Proyecto: Huayra About
# Modernización para Python 3.11 y GTK3
#
# License: GPLv3 (see http://www.gnu.org/licenses/gpl.html)
# -*- coding: utf-8 -*-


import gi

gi.require_version("Gtk", "3.0")

from gi.repository import Gtk

# Tabla
table = Gtk.Table(n_rows=6, n_columns=2, homogeneous=False)
table.set_col_spacings(10)
table.set_row_spacings(10)

table_row = 0

# Salida CLI
info_version = Gtk.Label()
salida_cli = ""


def add_row_to_table(label_label, label_text, row, tooltip="", destino="all"):
    global table_row
    global salida_cli

    if destino in ("all", "gui"):

        label = Gtk.Label()
        label.set_xalign(1.0)
        label.set_markup(label_label)

        text = Gtk.Label()
        text.set_xalign(0.0)
        text.set_markup(label_text)
        text.set_tooltip_text(tooltip)

        table.attach(label, 0, 1, table_row, table_row + 1)
        table.attach(text, 1, 2, table_row, table_row + 1)

        table_row += 1

    if destino in ("all", "cli"):
        salida_cli += f"{label_label}: {label_text}\n"


def solo_texto():
    info_version.set_markup(salida_cli)
    return info_version.get_text()
"""
info_version.set_markup(
      huayra()[0] + ': ' + huayra()[1] + '\n'
    + debian()[0] + ': ' + debian()[1] + '\n'
    + arch.Info.label() + ': ' + arch.Info.text() + '\n'
    + kernel()[2] + ': ' + kernel()[3] + '\n'
    + mem_label + ': ' + mem_texto + '\n'
    + micro_label + ': ' + micro_texto + '\n'
)
"""


#rint __name__
