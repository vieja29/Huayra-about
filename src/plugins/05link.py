# -*- coding: utf-8 -*-
# Copyright 2015 - Pedro Boliche <bolichep@gmail.com>
# Copyright 2021 - Matías De Lellis <mati86dl@gmail.com>
# Copyright 2026 - Ricardo Villar <rvillarbravo@gmail.com>
# Copyleft 2026 - Ricardo Villar (migración a Python 3.11 y GTK3)
#
# License: GPLv3 (see http://www.gnu.org/licenses/gpl.html)

import markup
import info_table


web_label = markup.label_set_markup("Sitio web")
URL = "https://huayra.educar.gob.ar"
web_link = markup.text_set_markup(f"<a href='{URL}'>{URL}</a>")

info_table.add_row_to_table(web_label, web_link, 6, "Sitio oficial del proyecto Huayra GNU/Linux", destino="gui")
