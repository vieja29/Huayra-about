#! /usr/bin/python
# -*- coding: utf-8 -*-
# Copyleft 2015 - Diego Accorinti (mejoras memoria y modelo de cpu)
# Copyright 2026 - Ricardo Villar <rvillarbravo@gmail.com>
#
# Proyecto: Huayra About
# Modernización para Python 3.11 y GTK3
# License: GPLv3 (see http://www.gnu.org/licenses/gpl.html)
import markup
import info_table
from subprocess import Popen, PIPE


# Memoria
with open('/proc/meminfo','r',encoding='utf-8') as f:
    memo = f.read().split()
mem_label = markup.label_set_markup('Memoria')
mem_texto = markup.text_set_markup(f"{int(memo[1]) // 1024}MB")

# CPU
s = ""
with open('/proc/cpuinfo','r',encoding='utf-8') as f:
    micro =f.read()
micro = (s.join(micro)).split()
micro_label = markup.label_set_markup('Microprocesador')

x = 0
while micro[x] != "name":
    x += 1

x += 1  # skip ":"
micro_texto = ""
while micro[x + 1] != "stepping":
    micro_texto = micro_texto + micro[x + 1] + " "
    x += 1
micro_texto = markup.text_set_markup(micro_texto)

info_table.add_row_to_table(mem_label, mem_texto, 3, "Memoria disponible")
info_table.add_row_to_table(micro_label, micro_texto, 4, "Modelo de microprocesador")
