#! /usr/bin/env python3
# -*- coding: utf-8 -*-
# Copyleft 2018 - Diego Accorinti <diegoacco@gmail.com>
# Copyright 2026 - Ricardo Villar <rvillarbravo@gmail.com>
# Copyleft 2026 - Ricardo Villar (migración a Python 3.11 y GTK3)
#
# License: GPLv3 (see http://www.gnu.org/licenses/gpl.html)

import markup
import info_table
import subprocess


LABEL = "Discos"

class Info:

    @staticmethod
    def discos():
        salida = subprocess.run(
            ["lsblk", "-d", "-P", "-o", "MODEL,SIZE,ROTA"],
            capture_output=True,
            text=True,).stdout.splitlines()
        listar_discos = []
        for linea in salida:
            datos = {}

            for campo in linea.split('" '):
                clave, valor = campo.replace('"', "").split("=", 1)
                datos[clave] = valor

            listar_discos.append({
                "modelo": datos["MODEL"],
                "size": datos["SIZE"],
                "tipo": "HDD" if datos["ROTA"] == "1" else "SSD",})

        return listar_discos

    @staticmethod
    def gui():
        return "\n".join(
            f'{d["tipo"]} {d["modelo"]} ({d["size"]})'
            for d in Info.discos())

    @staticmethod
    def uso_particiones():
        uso = subprocess.run(
            ["df", "-h"],
            capture_output=True,
            text=True,
        ).stdout.strip()
        return uso

    @staticmethod
    def text():
        resumen = "\n".join(
            f'{d["tipo"]} {d["modelo"]} ({d["size"]})'
            for d in Info.discos())

        uso = Info.uso_particiones()
        return (resumen + "\n\nUso del sistema de archivos:\n" + uso)

    @staticmethod
    def label():
        return LABEL

info_table.add_row_to_table(
    markup.label_set_markup(Info.label()),
    markup.text_set_markup(Info.gui()),
    2,
    "Discos instalados\n\nUso del sistema de archivos:\n" + Info.uso_particiones(),
    destino="gui",)

info_table.add_row_to_table(
    Info.label(),
    Info.text(),
    2,
    destino="cli",)

