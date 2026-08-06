#! /usr/bin/env python3
# -*- coding: utf-8 -*-
# Copyright 2015 - Pedro Boliche <bolichep@gmail.com>
# Copyright 2015 - Ignacio Juan Martín Benedetti <tranceway@gmail.com>
# Copyleft 2015 - Diego Accorinti (mejoras de memoria y modelo de CPU)
# Copyleft 2018 - Diego Accorinti (cambio del diseño para Huayra 4 y agregado de información sobre particiones y repositorios al copiar datos para reportes)
# Copyright 2026 - Ricardo Villar <rvillarbravo@gmail.com>
# Copyleft 2026 - Ricardo Villar (migración a Python 3.11 y GTK3)
#
# License: GPLv3 (see http://www.gnu.org/licenses/gpl.html)
"""
Acerca de Huayra.

Muestra información del sistema tanto en modo gráfico como
en la terminal mediante un conjunto de plugins.
"""


import argparse
import os
from pathlib import Path

import gi

gi.require_version("Gtk", "3.0")

from gi.repository import Gtk, Gdk, GdkPixbuf, GLib

import info_table  # Tabla donde los plugins agregan la información.
import rasti  # Carga automática de plugins.


APP_PATH = Path(__file__).resolve().parent

# Cargo plugins
rasti.load()

#
# Callbacks
#

def on_copy_clicked(widget):
    set_clipboard(info_table.solo_texto())
    show_copy_message()


def set_clipboard(text):
    clipboard = Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD)
    clipboard.set_text(text, -1)
    clipboard.store()

def hide_copy_message():
    message_label.hide()
    return False

def show_copy_message():
    message_label.show()
    GLib.timeout_add(2000, hide_copy_message)


# gui

window = Gtk.Window()
css = b"""
#copy-message {
    background: #F1F8E9;
    color: #2E7D32;
    border: 1px solid #A5D6A7;
    border-radius: 6px;
    padding: 6px;
    font-weight: bold;}
"""

provider = Gtk.CssProvider()
provider.load_from_data(css)

Gtk.StyleContext.add_provider_for_screen(
    Gdk.Screen.get_default(),
    provider,
    Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,)
window.set_title("Acerca de Huayra")
window_icon = APP_PATH  / "media" / "huayra-menu-huayra.svg"

window.set_icon_from_file(str(window_icon))

WINDOW_WIDTH = 600
WINDOW_HEIGHT = 428

window.set_default_size(WINDOW_WIDTH, WINDOW_HEIGHT)
window.set_resizable(False)

window.set_position(Gtk.WindowPosition.CENTER)

window.connect("destroy", Gtk.main_quit)
window.set_border_width(WINDOW_WIDTH // 30)  # 20

vbox = Gtk.Box(
    orientation=Gtk.Orientation.VERTICAL,
    spacing=0,)
vbox.set_homogeneous(True)

icon_theme = Gtk.IconTheme.get_default()
logo = Gtk.Image()
side = WINDOW_WIDTH // 5 * 2 // 5
wish_icon = "applications-huayra"
fallback_icon = window_icon
pixbuf = None
if icon_theme.has_icon(wish_icon):
    pixbuf = icon_theme.load_icon(
        wish_icon,
        side,
        Gtk.IconLookupFlags.FORCE_SVG,)
else:
    try:
        pixbuf = GdkPixbuf.Pixbuf.new_from_file_at_size(
            emer_icon, side, side)

    except GLib.GError:
        pass

if pixbuf is not None:
    logo.set_from_pixbuf(pixbuf)


fixed = Gtk.Fixed()
button_copy = Gtk.Button(label="Copiar info")
button_copy.set_size_request(120,36)
#button_copy.set_relief(Gtk.ReliefStyle.NONE)
button_copy.connect("clicked", on_copy_clicked)
fixed.put(button_copy, 470, 320)

button_close = Gtk.Button(label="Salir")
#2button_close.set_size_request(120,36)
button_close.connect("clicked", Gtk.main_quit)
fixed.put(button_close, 510, 370)

message_label = Gtk.Label(label="✓ Información copiada al portapapeles")
message_label.set_name("copy-message")
message_label.hide()

fixed.put(message_label, 300, 185)

def draw_background(widget, cr):
    try:
        background = GdkPixbuf.Pixbuf.new_from_file(
            os.path.join(APP_PATH, "media", "huayra-about-background.svg"))

        background = background.scale_simple(
            WINDOW_WIDTH,
            WINDOW_HEIGHT,
            GdkPixbuf.InterpType.BILINEAR,)

        Gdk.cairo_set_source_pixbuf(cr, background, 0, 0)
        cr.paint()

    except GLib.GError:
        pass

vbox.connect("draw", draw_background)


fixed.put(info_table.table, 0, 220)


vbox.add(fixed)

#window.set_focus(button_close)
window.add(vbox)

if __name__ == '__main__':

    parser = argparse.ArgumentParser()
    parser.add_argument('-g', '--gui', help='Muestra una ventana con la información de versión de huayra', action='store_true')
    parser.add_argument('-t','--tty',
      help='Muestra la información de versión de huayra en la terminal', action='store_true')
    args = parser.parse_args()

    if args.tty:
        print(info_table.solo_texto())
        raise SystemExit
window.show_all()
message_label.hide()
Gtk.main()
    


