# Copyleft 2018 - 12c
# Copyright 2026 - Ricardo Villar <rvillarbravo@gmail.com>
#
# Proyecto: Huayra About
# Modernización para Python 3.11 y GTK3
# License: GPLv3 (see http://www.gnu.org/licenses/gpl.html)

import markup
import info_table
import os.path
import subprocess


LABEL = "Placas de Red"


class Info:

    @staticmethod
    def text():
        process = subprocess.Popen(
                'lspci | grep -E "Network | network | Ethernet | ethernet | wireless | Wireless" | cut -c9-100',
                shell=True,
                stdout=subprocess.PIPE,
                text=True,)
        out, err = process.communicate()
        info = out.strip()
        info = '\n' + info
        return info

    @staticmethod
    def label():
        return LABEL


if __name__ == '__main__':
    #print (f,"{0}: {1}".format(Info.label(), Info.text()))
    pass

else:
    info_table.add_row_to_table(markup.label_set_markup(Info.label()), markup.text_set_markup(Info.text()), 2, "Placas de Red")
