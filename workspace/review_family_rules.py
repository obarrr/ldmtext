"""Per-FAMILIA rules for errores_1920_revision.xlsx: how to find the logged form
in a verse and what the corrected form is.  Each rule: (prefix of the family
name, regex for the 1920 form, function giving the corrected form or None
when only a description fits)."""
import re


def strip1(w):
    return w.translate(str.maketrans('áéíóúÁÉÍÓÚ', 'aeiouAEIOU'))


def cap_like(src, dst):
    return dst[0].upper() + dst[1:] if src[:1].isupper() else dst


W = r'(?<![\wáéíóúñÁÉÍÓÚÑ])'
E = r'(?![\wáéíóúñÁÉÍÓÚÑ])'

RULES = [
    ('-age', W + r'\w+age' + E, lambda m: m[:-3] + 'aje'),
    ('órdenes/ordenes', W + r'[Oo]rdenes' + E, lambda m: cap_like(m, 'órdenes')),
    ('"vino á suceder"', W + r'vino a suceder' + E, lambda m: 'vino á suceder'),
    ('acento agudo espurio', None, None),
    ('"él" por "el"', W + r'[Éé]l(?= (?:de|que|cual)\b)', lambda m: cap_like(m, 'el')),
    ('"país X" sin "de"', W + r'país (?!de\b)[A-ZÁÉÍÓÚ]\w+', lambda m: m.replace('país ', 'país de ', 1)),
    ('relativos', W + r'(?:[Qq]ui[ée]nes|[Qq]uién|[Dd]ónde|[Cc]uáles|[Cc]uál)' + E, lambda m: strip1(m)),
    ('"haber" existencial', W + r'(?:habían|hubieron|habrán|hayan|hubiesen|hubieran|habrían)' + E,
     lambda m: {'habían': 'había', 'hubieron': 'hubo', 'habrán': 'habrá', 'hayan': 'haya',
                'hubiesen': 'hubiese', 'hubieran': 'hubiera', 'habrían': 'habría'}[m]),
    ('demostrativos neutros', W + r'(?:[ÉéEe]st[oó]|[Éé]sto|[Aa]qu[ée]ll[oó]|[Éé]so)' + E,
     lambda m: strip1(m)),
    ('"aún" con tilde', W + r'[Aa]ún' + E, lambda m: strip1(m)),
    ('"por que" por "porque"', W + r'[Pp]or que' + E, lambda m: cap_like(m, 'porque')),
    ('"mas" adverbio', W + r'[Mm]as' + E, lambda m: cap_like(m, 'más')),
    ('participio concordado', W + r'(?:ha|han|había|habían|hubo|hubieron|haya|hayan|habrá|habrán)(?: se| le| les| lo| la| me| te| nos| os)? \w+(?:ad|id)(?:a|as|os)' + E,
     lambda m: re.sub(r'(ad|id)(a|as|os)$', r'\1o', m)),
    ('pasiva mixta', W + r'se (?:\w+ )?(?:ha|han|había|habían|haya|hayan|hubiese|hubiesen|habrá|habrán) sido \w+',
     lambda m: m[3:]),
    ('"transcurrir" pronominal', W + r'se (?:ha|han|había|habían|hubieron)(?: \w+)? (?:trans|tras)currido',
     lambda m: m[3:]),
    ('"para que" + futuro', W + r'para que (?:no )?\w+(?:re|ren|reis|remos)' + E, None),
    ('"satán" en minúscula', W + r'satán' + E, lambda m: 'Satán'),
    ('"hé aquí" con tilde', W + r'[Hh]é aquí', lambda m: cap_like(m, 'he aquí')),
    ('preposición "a" sin tilde', W + r'a' + E, lambda m: 'á'),
    ('"oid" sin tilde', W + r'[Oo]id' + E, lambda m: cap_like(m, 'oíd')),
    ('posesivo "mi" con tilde', W + r'[Mm]í(?= [a-záéíóúñ]{3,})', lambda m: cap_like(m, 'mi')),
    ('"cuando" + futuro', W + r'cuando (?:\w+ ){0,2}\w+(?:ará|erá|irá|arán|erán|irán|aréis|eréis|iréis)' + E, None),
    ('"dispertar"', W + r'[Dd]ispert\w*', lambda m: m.replace('ispert', 'espert', 1)),
    ('"cuan" sin tilde', W + r'[Cc]uan' + E, lambda m: cap_like(m, 'cuán')),
    ('"zelo"', W + r'[Zz]el\w+', lambda m: 'c' + m[1:] if m[0] == 'z' else 'C' + m[1:]),
    ('j por g', W + r'\w*(?:ij|ej|oj|aj)[eií]\w*', lambda m: re.sub(r'j(?=[eií])', 'g', m)),
    ('"todas los"', W + r'todas los' + E, lambda m: 'todos los'),
    ('adverbios en -mente', W + r'\w+mente' + E, None),
    ('grafía de época', W + r'(?:fé|piés|séis|ántes|fuíste|fuímos|linea)' + E,
     lambda m: {'fé': 'fe', 'piés': 'pies', 'séis': 'seis', 'ántes': 'antes', 'fuíste': 'fuiste',
                'fuímos': 'fuimos', 'linea': 'línea'}[m]),
    ('circum-', W + r'[Cc]ircum\w+', lambda m: m.replace('ircum', 'ircun', 1)),
]


def rule_for(family):
    for prefix, rx, fix in RULES:
        if family.startswith(prefix) or prefix in family:
            return rx, fix
    return None, None
