# -*- coding: utf-8 -*-
# Copyright 2015 - Pedro Boliche <bolichep@gmail.com>
# Copyright 2026 - Ricardo Villar <rvillarbravo@gmail.com>
#
# Proyecto: Huayra About
# Modernización para Python 3.11 y GTK3
# License: GPLv3 (see http://www.gnu.org/licenses/gpl.html)
import markup
import info_table
import os


def kernel():
    uname = os.uname()

    kver_label = markup.label_set_markup("Kernel")
    kver_text = markup.text_set_markup(uname.release)

    return kver_label, kver_text


info_table.add_row_to_table(kernel()[0], kernel()[1], 5, "Versión de compilación del kernel")

#rint __name__
