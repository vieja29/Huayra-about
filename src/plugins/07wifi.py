# -*- coding: utf-8 -*-
# Copyleft 2018 - 12c

# Copyright 2018 - Diego Accorinti <diegoacco@gmail.com>
# Copyright 2026 - Ricardo Villar <rvillarbravo@gmail.com>
# Copyleft 2026 - Ricardo Villar (migración a Python 3.11 y GTK3)
#
# License: GPLv3 (see http://www.gnu.org/licenses/gpl.html)

import markup
import info_table
import subprocess


LABEL = "Placas de Red"


class Info:

    @staticmethod
    def ip_local():
        try:
            return subprocess.check_output(
                ["hostname", "-I"],
                text=True
            ).split()[0]
        except Exception:
            return "No disponible"


    @staticmethod
    def ip_publica():
        try:
            return subprocess.check_output(
                ["wget", "-qO-", "https://ifconfig.me/ip"],
                text=True,
                timeout=5,
            ).strip()
        except Exception:
            return "No disponible"

    @staticmethod
    def text():
        info = subprocess.run(
            'lspci | grep -E "Network|network|Ethernet|ethernet|wireless|Wireless" | cut -c9-100',
            shell=True,
            capture_output=True,
            text=True,
            ).stdout.strip()
        return (
                f"IP local: {Info.ip_local()}\n"
                f"IP pública: {Info.ip_publica()}\n\n"
                f"Placas:\n{info}")

    @staticmethod
    def label():
        return LABEL



info_table.add_row_to_table(
        markup.label_set_markup("IP local"),
        markup.text_set_markup(Info.ip_local()),
        2,
        "Dirección IP local",
        destino="gui",)

info_table.add_row_to_table(
        markup.label_set_markup("IP pública"),
        markup.text_set_markup(Info.ip_publica()),
        2,
        "Dirección IP pública",
        destino="gui",)

info_table.add_row_to_table(
        Info.label(),
        Info.text(),2,
        destino="cli",)    
