# -*- coding: utf-8 -*-
# Copyright 2015 - Pedro Boliche <bolichep@gmail.com>
# Copyright 2026 - Ricardo Villar <rvillarbravo@gmail.com>
# Copyleft 2026 - Ricardo Villar (migración a Python 3.11 y GTK3)
#
# License: GPLv3 (see http://www.gnu.org/licenses/gpl.html)

import markup
import info_table
import os


def kernel():
    uname = os.uname()

    kver_label = markup.label_set_markup("Kernel")
    kver_text = markup.text_set_markup(uname.release)

    return kver_label, kver_text


kver_label, kver_text = kernel()

info_table.add_row_to_table(
    kver_label,
    kver_text,
    5,
    "Versión del kernel Linux",)


