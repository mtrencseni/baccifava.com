"""Hungarian versions of the one-line speaker descriptions on the map hover card.

render.py calls why_hu(w) for every person and emits the result as "wh" when it differs
from the English "w". Company names, product names and URLs stay as they are; only the
descriptive phrases are translated. Add new phrases to EXACT, or let the patterns below
handle "author of X", "creator of X" and similar.
"""
import re

EXACT = {
    'author of Specification by Example and Impact Mapping': 'a Specification by Example és az Impact Mapping szerzője',
    'author of xUnit Test Patterns': 'az xUnit Test Patterns szerzője',
    'editor of 97 Things Every Programmer Should Know': 'a 97 Things Every Programmer Should Know szerkesztője',
    'coined CQRS': 'a CQRS fogalmának megalkotója',
    'coined the term DevOps': 'a DevOps kifejezés megalkotója',
    'engineering leader at eBay, Google, WeWork': 'mérnöki vezető (eBay, Google, WeWork)',
    'reinforcement learning researcher': 'megerősítéses tanulással foglalkozó kutató',
    'QuickCheck co-creator': 'a QuickCheck egyik megalkotója',
    'Smashing Magazine co-founder': 'a Smashing Magazine társalapítója',
    'The Pragmatic Engineer newsletter': 'a The Pragmatic Engineer hírlevél szerzője',
    'Agile Psychologist': 'agilis pszichológus',
    'Freelance': 'szabadúszó',
    'Independent': 'független szakértő',
    'Self Employed,': 'egyéni vállalkozó',
    'Global Advisor on Information Infrastructure': 'globális tanácsadó, információs infrastruktúra',
    'Norwegian Labour and Welfare Administration': 'Norvég Munkaügyi és Jóléti Hivatal',
}

ROLES = {'author': 'szerzője', 'co-author': 'társszerzője', 'creator': 'megalkotója',
         'editor': 'szerkesztője', 'co-creator': 'egyik megalkotója', 'co-founder': 'társalapítója'}


def article(word):
    """Hungarian definite article: 'az' before a vowel sound, else 'a'."""
    return 'az' if word[:1].upper() in 'AÁEÉIÍOÓÖŐUÚÜŰ' else 'a'


def why_hu(w):
    if w in EXACT:
        return EXACT[w]
    m = re.fullmatch(r'(author|co-author|creator|co-creator|editor|co-founder) of (.+)', w)
    if m:
        return f'{article(m[2])} {m[2]} {ROLES[m[1]]}'
    return w
