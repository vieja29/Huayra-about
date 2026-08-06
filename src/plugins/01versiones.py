# -*- coding: utf-8 -*-
# Copyright 2015 - Pedro Boliche <bolichep@gmail.com>
# Copyright 2026 - Ricardo Villar <rvillarbravo@gmail.com>
# Copyleft 2026 - Ricardo Villar (migración a Python 3.11 y GTK3)
#
# License: GPLv3 (see http://www.gnu.org/licenses/gpl.html)

import markup
import info_table
from aptsources import sourceslist

HUAYRA_SUITES = {
    "1.0": "brisa",
    "2.0": "pampero",
    "3.0": "sud",
    "4.0": "zonda",
    "5.0": "austral",
    "6.0": "norte",
    "6.5": "rafaga",
    "Huayra Bonaerense": "rosas",}

DEBIAN_SUITES = {
    "6": "squeeze",
    "7": "wheezy",
    "8": "jessie",
    "9": "stretch",
    "10": "buster",
    "11": "bullseye",
    "12": "bookworm",
    "13": "trixie",}

def get_suites(sources):
    return [entry.dist for entry in sources if not entry.disabled]


def proc_found(raw, done, distro):
    if distro in raw:
        done.append(distro)
        raw.remove(distro)

    return raw, done


def found_suites_from_sources():
    sources = sourceslist.SourcesList()

    found = list(set(get_suites(sources)))

    huayras = []
    HUAYRA_SUFFIXES = ("","-updates","-proposed",)
    
    for suite in HUAYRA_SUITES.values():
        for suffix in HUAYRA_SUFFIXES:
            found, huayras = proc_found(found, huayras, suite + suffix)

    debian_names = [
        "stable",
        "oldstable",
        "oldoldstable",
        "testing",
        "unstable",
        "experimental",
        "sid",]

    debian_names.extend(DEBIAN_SUITES.values())

    debians = []
    DEBIAN_SUFFIXES = ("", "-updates", "/updates", "-proposed-updates", "-backports","-security")
    for suite in debian_names:
        for suffix in DEBIAN_SUFFIXES:
            found, debians = proc_found(found, debians, suite + suffix)

    huayra = ",".join(str(i) for i in huayras)
    debian = ",".join(str(i) for i in debians)
    resto = ",".join(str(i) for i in found)

    return huayra, debian, resto


def check_sources_debian():
    nil, debian_sources_repos, nil = found_suites_from_sources()
	#debian_sources_repos, nil, nil = found_suites_from_sources()
    return debian_sources_repos


def check_sources_huayra():
    huayra_sources_repos, nil, nil = found_suites_from_sources()
    return huayra_sources_repos


_SUITES_CONOCIDAS = set(DEBIAN_SUITES.values()) | {
    "stable", "oldstable", "oldoldstable",
    "testing", "unstable", "experimental", "sid",}


def base_suite_name(suites_csv):
    """A partir de la lista de suites detectadas en las fuentes apt
    (p.ej. 'bookworm,bookworm-updates,bookworm-backports,bookworm-security')
    devuelve solo el nombre de la suite base, sin sufijos: 'bookworm'.
    """
    if not suites_csv:
        return "desconocida"

    suites = suites_csv.split(",")

    for suite in suites:
        if suite in _SUITES_CONOCIDAS:
            return suite

    # Si ninguna coincide exactamente con una suite conocida
    # (por ejemplo repos de terceros), usamos la más corta como
    # aproximación razonable a la suite "base".
    return min(suites, key=len)


def format_repos_tooltip(suites_csv):
    """Formatea la lista de suites encontradas para mostrarla en el
    tooltip, una por línea y con mayúscula inicial."""
    if not suites_csv:
        return "Sin repositorios detectados"

    return "\n".join(s.title() for s in suites_csv.split(","))


def huayra():
    try:
        with open('/etc/lsb-release', 'r',encoding='utf-8')as f:
            lsb_list=f.read().replace('\n', '=').split('=')
    except IOError:
        lsb_list = []
    lsb_release = dict(zip(lsb_list[0::2], lsb_list[1::2]))

    if lsb_release.get("DISTRIB_ID") == 'Huayra':  # lsb_release identifica correctamente una instalación de Huayra.
        huayra_raw_ver = lsb_release.get("DISTRIB_RELEASE")
        huayra_code_name = lsb_release.get("DISTRIB_CODENAME")

    else:
        try:
            huayra_raw_ver = open('/etc/huayra_version', 'r').read()[:-1]
            huayra_code_name = HUAYRA_SUITES.get(huayra_raw_ver, "desconocida")
        except IOError:  # Huayra todavía no es consciente de sí mismo
            huayra_code_name = 'brisa'
            huayra_raw_ver = '1.X'

    huayra_label = markup.label_set_markup('Versión')
    huayra_text = markup.text_set_markup(f"Huayra {huayra_raw_ver} ({huayra_code_name.title()})")        
    return huayra_label, huayra_text


def debian():
    fuentes_debian = check_sources_debian()
    base_code_name = base_suite_name(fuentes_debian)
    try:
        with open('/etc/debian_version', 'r', encoding='utf-8') as f:
            base_dist_ver= f.read().split()
    except:
        base_dist_ver = ['']

    base_dist_issue = "Debian"
    debian_label = markup.label_set_markup('Base')
    debian_text = markup.text_set_markup(f"{base_dist_issue} {base_dist_ver[0]} ({base_code_name.title()})")
    debian_tooltip = f"Versión base de Debian\nRepositorios habilitados:\n{format_repos_tooltip(fuentes_debian)}"
    return debian_label, debian_text, debian_tooltip


fuentes_huayra = check_sources_huayra()
huayra_tooltip = f"Versión de Huayra\nRepositorios habilitados:\n{format_repos_tooltip(fuentes_huayra)}"
info_table.add_row_to_table(huayra()[0], huayra()[1], 0, huayra_tooltip)

_debian_label, _debian_text, _debian_tooltip = debian()
info_table.add_row_to_table(_debian_label, _debian_text, 1, _debian_tooltip)

