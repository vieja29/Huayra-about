#! /usr/bin/env python3
# -*- coding: utf-8 -*-
# Copyright 2015 - Pedro Boliche <bolichep@gmail.com>
# Copyright 2026 - Ricardo Villar <rvillarbravo@gmail.com>
# Copyleft 2026 - Ricardo Villar (migración a Python 3.11 y GTK3)
#
# License: GPLv3 (see http://www.gnu.org/licenses/gpl.html)

"""
Funciones auxiliares para aplicar marcado Pango a las etiquetas GTK.
"""


LABEL_START_MARKUP = '<span font_style="normal" font_weight="bold" color="black">'
LABEL_END_MARKUP = '</span>'
TEXT_START_MARKUP = '<span size="smaller" color="black">'
TEXT_END_MARKUP = '</span>'



def label_set_markup(text):
    return f"{LABEL_START_MARKUP}{str(text)}{LABEL_END_MARKUP}"


def text_set_markup(text):
    return f"{TEXT_START_MARKUP}{str(text)}{TEXT_END_MARKUP}"
