#! /usr/bin/python
# -*- coding: utf-8 -*-
# Copyleft 2018 - Diego Accorinti 
# Copyright 2026 - Ricardo Villar <rvillarbravo@gmail.com>
#
# Proyecto: Huayra About
# Modernización para Python 3.11 y GTK3

# License: GPLv3 (see http://www.gnu.org/licenses/gpl.html)
import markup
import info_table
import os.path
import subprocess


LABEL = "Discos y Particiones"


class Info:

    @staticmethod
    def text():
        cmd = ['df', '-h']
        process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                text=True)

        out, err = process.communicate()
        info = "\n" + out.strip()
        return info

    @staticmethod
    def label():
        return LABEL

if __name__ == '__main__':
    #print (Info.label())
    print (Info.text())
    pass

else:
    info_table.add_row_to_table(markup.label_set_markup(Info.label()), markup.text_set_markup(Info.text()), 2, "Discos y Particiones.")

