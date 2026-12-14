# -*- coding: utf-8 -*-
"""Inline data/dialogues.json into the game so the deliverable stays ONE html file.

The game is built from src/game.template.html: the single token
__DIALOGUES__ is replaced with the parsed dialogue JSON. Nothing else is
touched, so the shipped index.html is byte-identical to the template apart from
the data block.
"""
import json

TPL = '/downloads/layla/src/game.template.html'
OUT = '/downloads/layla/index.html'
DATA = '/downloads/layla/data/dialogues.json'

tpl = open(TPL, encoding='utf-8').read()
data = open(DATA, encoding='utf-8').read().strip()
doc = json.loads(data)
assert doc.get('days'), 'dialogues.json has no days'
import os
PLAN = '/downloads/layla/data/voice_plan.json'
voices = {}
if os.path.exists(PLAN):
    plan = json.load(open(PLAN, encoding='utf-8'))
    for row in plan.get('lines', []):
        f = os.path.join('/downloads/layla', row['file'])
        if os.path.exists(f):
            voices[row['id']] = row['file']
print('voice clips found: %d' % len(voices))
token = '__DIALOGUES__'
assert tpl.count('__VOICES__') == 1, 'template must contain exactly one voices token'
assert tpl.count(token) == 1, 'template must contain exactly one data token'
out = tpl.replace(token, data).replace('__VOICES__', json.dumps(voices, ensure_ascii=False))
open(OUT, 'w', encoding='utf-8').write(out)
print('index.html written: %d KB, %d days inlined' % (len(out.encode()) // 1024, len(doc['days'])))
