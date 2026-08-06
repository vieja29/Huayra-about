#! /usr/bin/env python3
# -*- coding: utf-8 -*-

# Copyright 2015 - Ignacio Juan Martín Benedetti <tranceway@gmail.com>
# Copyright 2026 - Ricardo Villar <rvillarbravo@gmail.com>
# Copyleft 2026 - Ricardo Villar (migración a Python 3.11 y GTK3)
#
# License: GPLv3 (see http://www.gnu.org/licenses/gpl.html)


import subprocess
import info_table
import markup
from pathlib import Path

LABEL = "Arquitectura"


class Info:
    @staticmethod
    def text():
        result = subprocess.run(
            ["uname", "-m"],
            capture_output=True,
            text=True,
            check=True,)

        info = result.stdout.strip()

        if Path("/sys/firmware/efi").exists():
            info += " (modo UEFI)"
        else:
            info += " (modo BIOS)"

        return info

    @staticmethod
    def label():
        return LABEL


if __name__ == "__main__":
    print(f"{Info.label()}: {Info.text()}")
else:
    info_table.add_row_to_table(
        markup.label_set_markup(Info.label()),
        markup.text_set_markup(Info.text()),
        2,
        "Arquitectura del sistema.",)
