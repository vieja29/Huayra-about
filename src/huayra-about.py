#! /usr/bin/env python3
# -*- coding: utf-8 -*-
# Copyright 2015 - Pedro Boliche <bolichep@gmail.com>
# Copyright 2015 - Ignacio Juan Martín Benedetti <tranceway@gmail.com>
# Copyleft 2015 - Diego Accorinti (mejoras memoria y modelo de cpu)
# Copyleft 2018 - Diego Accorinti (cambio diseño Huayra 4 - agregado de información sobre particiones y repositorios al copiar datos para reporte.)
#Copyright 2026 Ricardo Villar <rvillarbravo@gmail.com>

#Modernización para Python 3.11

# License: GPLv3 (see http://www.gnu.org/licenses/gpl.html)

import rasti    # automatic plugin load
import markup
import info_table  # table to add rows 'crappy(only) plugin api'
import argparse
import glob
import gi

gi.require_version("Gtk", "3.0")

from gi.repository import Gtk, Gdk, GdkPixbuf, GLib
import os  # k

from subprocess import check_output, Popen, PIPE

APP_PATH = os.path.dirname(os.path.realpath(__file__))

# Cargo plugins
rasti.load()

#
# Callbacks
#


def button_press(widget, event):
    if event.type == Gdk.EventType.BUTTON_PRESS and event.button == 3:
        widget.popup(None, None, None, event.button, event.time)
        return True
    return False


def menu_item_copy_response(widget, string):
    set_clipboard(info_table.solo_texto())


def set_clipboard(text):
    clipboard = Gtk.clipboard_get(gtk.gdk.SELECTION_CLIPBOARD)
    clipboard.set_text(text)


def on_window_delete_event(widget, event):
    return False


def on_window_destroy(widget):
    Gtk.main_quit()
    return False


def on_close_clicked(widget):
    Gtk.main_quit()
    return False


# row -> present
# gui

window = Gtk.Window()
window.set_title("Acerca de Huayra")
window_icon = os.path.join(APP_PATH, 'media', 'huayra-menu-huayra.svg')
window.set_icon_from_file(window_icon)

width = 600
height = 428

window.set_default_size(width, height)
window.set_resizable(False)

window.set_position(Gtk.WindowPosition.CENTER)
window.connect("delete-event", on_window_delete_event)
window.connect("destroy", on_window_destroy)
window.set_border_width(width // 30)  # 20

vbox = Gtk.Box(
    orientation=Gtk.Orientation.VERTICAL,
    spacing=0,)
vbox.set_homogeneous(True)

icon_theme = Gtk.IconTheme.get_default()
logo = Gtk.Image()
side = width // 5 * 2 // 5
wish_icon = "applications-huayra"
emer_icon = window_icon
if icon_theme.has_icon(wish_icon):
    pixbuf = icon_theme.load_icon(
        wish_icon,
        side,
        Gtk.IconLookupFlags.FORCE_SVG,)
else:
    try:
        pixbuf = gtk.gdk.pixbuf_new_from_file_at_size(emer_icon, side, side)

    except GLib.GError:
        pass

if 'pixbuf' in locals():
    logo.set_from_pixbuf(pixbuf)


fixed = Gtk.Fixed()

#button_close = Gtk.Button(label=" Cerrar ")
#button_close.connect("clicked", on_close_clicked)
#button_close.connect_object("clicked", Gtk.Widget.destroy, window)
#button_close.set_tooltip_text("Cerrar acerca de Huayra")

menu = Gtk.Menu()
menu_item_copy = Gtk.MenuItem(label="Copiar al portapapeles")
menu_item_copy.set_tooltip_text("Copiar al portapapeles")
menu.append(menu_item_copy)
menu_item_copy.connect("activate", menu_item_copy_response, " Texto")
menu_item_copy.show()
button_menu = Gtk.Button()

image = Gtk.Image()
image.set_from_file(os.path.join(APP_PATH, 'media', 'compartir.svg'))
button_menu.set_image(image)
button_menu.set_relief(Gtk.ReliefStyle.NONE)

button_menu.connect_object("event", button_press, menu)


def draw_background(widget, cr):
    try:
        background = GdkPixbuf.Pixbuf.new_from_file(
            os.path.join(APP_PATH, "media", "huayra-about-background.svg"))

        background = background.scale_simple(
            width,
            height,
            GdkPixbuf.InterpType.BILINEAR,)

        Gdk.cairo_set_source_pixbuf(cr, background, 0, 0)
        cr.paint()

    except GLib.GError:
        pass

vbox.connect("draw", draw_background)


fixed.put(info_table.table, 0, 220)
fixed.put(button_menu, 490, 320)
#fixed.put(button_close, 480, 330)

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
    else:
        window.show_all()
        Gtk.main()
    


