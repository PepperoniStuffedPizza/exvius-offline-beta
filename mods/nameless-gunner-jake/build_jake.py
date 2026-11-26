"""Rework Nameless Gunner Jake (7* 100012007, series 100012005) with the user's kit.

Reads the r34 tables under /home/claude/nvj/r34 and writes a drop-in tree under
/home/claude/nvj/out/exvius/data (native/... and static/...).
"""
import json, struct, os, copy, hashlib

SRC = '/home/claude/nvj/r34'
OUT = '/home/claude/nvj/out/exvius/data'
J = lambda x: json.dumps(x, separators=(',', ':'), ensure_ascii=False)

def frames(n, start=40, step=5):
    base, extra = divmod(100, n)
    return '-'.join('%d:%d:2:2' % (start + step * k, base + (1 if k < extra else 0)) for k in range(n))

ACTIVE = ['222900', '222910', '222920', '222930', '222940', '222960', '227992', '227993',
          '505800', '505780', '505790', '508263', '508260']
NONE8 = '0,0,0,0,0,0,0,0'

# kind: 'atk' active attack, 'sup' active support, 'pas' passive, 'wrap' cooldown wrapper
K = {}
def kit(i, kind, name, desc, eff, par, tgt, mp=0, hits=None, elem=NONE8, keep_enh=False):
    K[i] = dict(kind=kind, name=name, desc=desc, eff=eff, par=par, tgt=tgt, mp=mp,
                hits=hits, elem=elem, keep_enh=keep_enh)

E, A, S = (1, 2), (2, 2), (3, 0)   # all enemies, all allies, self
SE = (1, 1)                        # single enemy

for i, nm, el, idx, extra in [
        ('222900', 'Flame Assault', 'fire', 0, None),
        ('222910', 'Ice Assault', 'ice', 1, None),
        ('222920', 'Electro Assault', 'lightning', 2, ('paralysis', 4)),
        ('222930', 'Light Assault', 'light', 6, ('blind', 1))]:
    res = ['0'] * 8; res[idx] = '-129'
    imb = ['0'] * 8; imb[idx] = '100'
    el8 = ['0'] * 8; el8[idx] = '1'
    eff = [1, 33, 95]; par = ['0,0,0,0,0,0,23000,0', ','.join(res) + ',1,3', ','.join(imb) + ',3,1']
    tg = [E, E, S]
    d = 'Damage and reduce %s resistance for all enemies, and add %s element to own physical attack' % (el, el)
    if extra:
        st = ['0'] * 8; st[extra[1]] = '-50'
        eff.append(7); par.append(','.join(st) + ',1,3'); tg.append(E)
        d = 'Damage and reduce %s and %s resistance for all enemies, and add %s element to own physical attack' % (el, extra[0], el)
    kit(i, 'atk', nm, d, eff, par, tg, mp=72, hits=None, elem=','.join(el8), keep_enh=True)

kit('222960', 'atk', 'Break Style+', 'Damage and reduce ATK and MAG for one enemy and enable breakdown for two turns',
    [1, 24, 100], ['0,0,0,0,0,0,22000,0', '-89,0,-89,0,3,1', '2,505800,9999,2,1,0'], [SE, SE, S],
    mp=120, hits=6, keep_enh=True)
kit('505800', 'atk', 'Breakdown', 'Damage and reduce DEF and SPR for one enemy',
    [1, 24], ['0,0,0,0,0,0,22000,0', '0,-89,0,-89,3,1'], [SE, SE], mp=90, hits=6)
kit('227992', 'atk', 'Plasma Wave', 'Damage all enemies, damage all enemies next turn, and inflict blind on all enemies',
    [1, 13, 6], ['0,0,0,0,0,0,22000,0', '1,0,0,2,2000100,14000', '0,100,0,0,0,0,0,0,1'], [E, E, E],
    mp=88, hits=27)
kit('227993', 'atk', 'Alpha Cannon', 'Damage one enemy, enable last shot and fatal barrage, and boost their damage for three turns',
    [1, 100, 136], ['0,0,0,0,0,0,28000,0', '2&2,505780&505790,9999,3,1,0', '505780&505790,0,0,8000,3,1,1116,0'],
    [SE, S, S], mp=72, hits=8)
kit('508261', 'sup', 'Killer Assault', '(One use every 4 turns) Boost own ATK, enable last shot for two turns, and boost its damage for one turn',
    [3, 100, 136], ['400,0,0,0,4,1', '2,508263,9999,2,1,0', '508263,0,0,40000,1,1,1116,0'], [S, S, S], mp=0)
kit('227991', 'wrap', 'Killer Assault', '(One use every 4 turns) Boost own ATK, enable last shot for two turns, and boost its damage for one turn',
    [130], ['508261,0,3:0,1'], [S], mp=0)
kit('508260', 'atk', 'Flawless Recklessness', '(One use every 3 turns) Deal partial unmitigated fire, ice, lightning, water, wind and earth damage to all enemies and reduce their resistance to those elements',
    [21, 33], ['0,0,37000,-70', '-90,-90,-90,-90,-90,-90,0,0,1,3'], [E, E], mp=350, hits=1, elem='1,1,1,1,1,1,0,0')
kit('222940', 'wrap', 'Flawless Recklessness', '(One use every 3 turns) Deal partial unmitigated fire, ice, lightning, water, wind and earth damage to all enemies and reduce their resistance to those elements',
    [130], ['508260,0,2:0,1'], [E], mp=350)
kit('222950', 'sup', 'Reload', 'Reduce turns required to use cooldown abilities for caster',
    [170], ['10,0'], [S], mp=0)
kit('222970', 'sup', 'Determined Tactics', 'Boost physical damage against humans, machina, beasts, demons, dragons, undead, stone and aquatic monsters for all allies and enable reload for three turns',
    [92, 100], ['5&150,6&150,1&150,4&150,7&150,12&150,10&150,3&150,3,1', '2,222950,9999,3,1,0'], [A, A], mp=0)
kit('222990', 'pas', "Who Needs Safety?!", 'Boost damage limit for chains, and boost HP by 2000, ATK by 750 and MP by 300',
    [98, 89], ['0,100,0,1', '750,0,0,0,2000,300'], [S, S])
kit('508262', 'sup', 'Weak Heart Strings', 'Cover against physical and magic attacks and fill LB gauge',
    [96, 96, 125], ['1,0,55,55,100,100,2,1,1', '2,0,55,55,100,100,2,1,1', '2000,2000'], [S, S, S], mp=0)
kit('223000', 'pas', 'Weak Heart Strings ♡', 'Cover allies against physical and magic attacks and fill LB gauge every turn when Heavenly Technician Lid is in party and not KO’d',
    [10002], ['100011905,99,508262,0'], [S])
kit('227996', 'pas', 'The Power to Lead', 'Boost physical damage against humans and machina, and nullify poison, sleep and confusion',
    [11, 11, 2], ['5,150,0', '6,150,0', '100,0,100,0,0,100,0,0'], [S, S, S])
kit('227994', 'pas', 'Trigger Finger', 'Enable specific abilities to be used three times in one turn (Activate one time each regardless of equipment conditions)',
    [53], ['3,227994,-1,' + '&'.join(ACTIVE) + ',1,0'], [S])
kit('227997', 'pas', "Marksman's Knack", 'Boost physical damage against machina, humans, stone, avian and aquatic monsters',
    [11, 11, 11, 11, 11], ['6,150,0', '5,150,0', '10,100,0', '2,100,0', '3,75,0'], [S] * 5)
kit('225990', 'pas', 'Perfect Timing', 'Boost MP by 50%, ATK by 100% and critical hit rate, and decrease chance of being targeted',
    [1, 25], ['100,0,0,0,0,50,20', '50'], [S, S])
kit('223010', 'pas', "You've Ticked Me Off!", 'Boost ATK and DEF by 250% for two turns when HP falls below 50%',
    [4, 4], ['1,250,9999,50,0,2', '2,250,9999,50,0,2'], [S, S])
kit('227995', 'pas', 'Conversion', 'Boost MP by 30%, boost equipment ATK when a single two-handed weapon or two weapons are equipped, and boost damage of the assault abilities',
    [1, 13, 69, 73, 73, 73, 73],
    ['0,0,0,0,0,30,0', '200,25,2', '1,100', '222900,0,0,5000', '222910,0,0,5000', '222920,0,0,5000', '222930,0,0,5000'],
    [S] * 7)
kit('222850', 'pas', 'Absorber', 'Partially absorb MP when attacked with magic and chance of countering physical attacks by filling own LB gauge',
    [30, 49], ['30', '45,5,505740,1'], [S, S])
kit('505740', 'sup', 'Absorber', 'Fill own LB gauge', [125], ['800,800'], [S], mp=0)
kit('227932', 'pas', 'Mega Charge / Rebel', 'Boost LB damage by 100%, boost ATK by 1000 and boost LB gauge fill rate by 200%',
    [68, 89, 31], ['100', '1000,0,0,0,0,0', '200'], [S, S, S])

TEMPLATE = {'atk': '222900', 'sup': '508261', 'pas': '227997', 'wrap': '227991'}

def ability_row(orig, tmpl, i, k):
    r = copy.deepcopy(tmpl)
    for f in ('Ga5V42LZ', 'Z0EN6jSh', '0HUPxDf1'):
        if orig and f in orig: r[f] = orig[f]
    r['Ga5V42LZ'] = i
    r['G4L0YIB2'] = k['name']
    n = len(k['eff'])
    r['2kq0BpnD'] = '@'.join(map(str, k['eff']))
    r['Ha9G5sCS'] = '@'.join(k['par'])
    r['PI18xnkD'] = '@'.join(['0'] * n)
    r['a4hXTIm0'] = '@'.join(str(t[0]) for t in k['tgt'])
    r['oPD4yL58'] = '@'.join(str(t[1]) for t in k['tgt'])
    r['8cY9hejo'] = str(k['mp'])
    r['Jn6BbR2P'] = k['elem']
    r['a9DvZ70c'] = frames(k['hits']) if k['hits'] else (orig['a9DvZ70c'] if orig and k['kind'] == 'atk' else '')
    # Enhanced (+1/+2) versions are separate ability ids that still carry the old kit,
    # so enhancements are switched off for every reworked ability.
    r['5A8SmwyC'] = ''
    if orig and k['kind'] == 'pas' and 't5Q4wZ7v' in orig:
        r['t5Q4wZ7v'] = orig['t5Q4wZ7v']      # keep Conversion's equip condition
    return r

def edit_lines(path, key, fn):
    """Rewrite only lines whose `key` value fn changes; return new bytes and count."""
    lines = open(path, 'rb').read().split(b'\n')
    out, n = [], 0
    for l in lines:
        if not l.strip():
            out.append(l); continue
        x = json.loads(l)
        y = fn(x)
        if y is None:
            continue                       # drop row
        if y is not x or y != json.loads(l):
            out.append(J(y).encode()); n += 1
        else:
            out.append(l)
    return b'\n'.join(out), n

def write(rel, raw):
    p = os.path.join(OUT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'wb').write(raw); return p

report = {}

# ---- abilities --------------------------------------------------------------
def abilities(path):
    rows = {}
    for l in open(path, 'rb'):
        if l.strip():
            x = json.loads(l); rows[x['Ga5V42LZ']] = x
    def fn(x):
        i = x['Ga5V42LZ']
        if i in K:
            k = K[i]
            return ability_row(x, rows[TEMPLATE[k['kind']]], i, k)
        return x
    return edit_lines(path, 'Ga5V42LZ', fn)

for src, dests in [('native/mst/Ver669_TK61DudV.dat', ['native/mst/Ver667_TK61DudV.dat', 'native/mst/Ver668_TK61DudV.dat', 'native/mst/Ver669_TK61DudV.dat']),
                   ('static/mst_decoded/F_ABILITY_MST.ndjson', ['static/mst_decoded/F_ABILITY_MST.ndjson'])]:
    raw, n = abilities(os.path.join(SRC, src)); report[src] = n
    for d in dests: write(d, raw)

# ---- learn schedule ---------------------------------------------------------
SCHED = {('0', '1'): '225990,227997', ('0', '12'): '222900', ('0', '25'): '222910', ('0', '38'): '223010',
         ('0', '51'): '222920', ('0', '69'): '222930', ('0', '80'): '222960',
         ('6', '1'): '101370', ('6', '14'): '227992', ('6', '29'): '227993', ('6', '43'): '222940',
         ('6', '58'): '227991', ('6', '76'): '222970', ('6', '90'): '227994', ('6', '100'): None,
         ('7', '101'): '227995', ('7', '105'): '222990', ('7', '110'): '223000', ('7', '115'): '227996',
         ('7', '120'): None}
def sched(x):
    if x['woghJa61'] != '100012005': return x
    key = (x['2EusAP6T'], x['7wV3QZ80'])
    if key not in SCHED: raise SystemExit('unexpected schedule row %r' % (key,))
    if SCHED[key] is None: return None
    y = dict(x); y['1Zsh27mS'] = SCHED[key]; return y
for src, dests in [('native/mst/Ver380_Eb5ewi87.dat', ['native/mst/Ver379_Eb5ewi87.dat', 'native/mst/Ver380_Eb5ewi87.dat']),
                   ('static/mst_decoded/F_UNIT_SERIES_LV_ACQUIRE_MST.ndjson', ['static/mst_decoded/F_UNIT_SERIES_LV_ACQUIRE_MST.ndjson'])]:
    raw, n = edit_lines(os.path.join(SRC, src), 'woghJa61', sched); report[src] = n
    for d in dests: write(d, raw)

# ---- unit stats -------------------------------------------------------------
KITSTAT = {'em5hx4FX': 2377, 'L0MX7edB': 271, 'o7Ynu1XP': 392, '6tyb58Kc': 93, 'Y9H6TWnv': 37, 'sa8Ewx3H': 88}
def unit(x):
    if x['3HriTp6B'] != '100012007': return x
    y = dict(x)
    for f, v in KITSTAT.items():
        mn, mx, *rest = x[f].split(',')
        y[f] = ','.join([str(v), str(round(v * int(mx) / int(mn)))] + rest)
    return y
for src in ['native/mst/Ver402_SsidX62G.dat', 'static/mst_decoded/F_UNIT_MST.ndjson']:
    raw, n = edit_lines(os.path.join(SRC, src), '3HriTp6B', unit); report[src] = n; write(src, raw)

# ---- limit burst ------------------------------------------------------------
LBPAR = '0,0,50000,-70@0,-99,0,-99,2,1'
def lb(x):
    if x.get('PR2HIc71') != '100012007': return x
    y = dict(x); y['Ha9G5sCS'] = LBPAR; return y
for src in ['native/mst/Ver351_c5T4PIyL.dat', 'static/mst_decoded/F_LIMITBURST_MST.ndjson']:
    raw, n = edit_lines(os.path.join(SRC, src), 'PR2HIc71', lb); report[src] = n; write(src, raw)
raw, n = edit_lines(os.path.join(SRC, 'static/mst_decoded/F_LIMITBURST_LV_MST.ndjson'), 'PR2HIc71', lb)
report['static lb lv'] = n; write('static/mst_decoded/F_LIMITBURST_LV_MST.ndjson', raw)
# native LB level table plus its offset index
raw, n = edit_lines(os.path.join(SRC, 'native/mst/Ver325_0EvyjKh8.dat'), 'PR2HIc71', lb); report['native lb lv'] = n
idx = open(os.path.join(SRC, 'native/mst/0EvyjKh8.i'), 'rb').read()
H = 10; cnt = (len(idx) - H) // 16; tail = idx[H + 16 * cnt:]
old = [struct.unpack_from('<IIII', idx, H + 16 * k) for k in range(cnt)]
pos, recs, off = {}, [], 0
for l in raw.split(b'\n'):
    if l.strip():
        x = json.loads(l); pos[(int(x['PR2HIc71']), int(x['7wV3QZ80']))] = (off, len(l))
    off += len(l) + 1
for (u, v, o, L) in old:
    o2, L2 = pos[(u, v)]; recs.append(struct.pack('<IIII', u, v, o2, L2))
assert len(recs) == cnt
write('native/mst/Ver325_0EvyjKh8.dat', raw)
write('native/mst/0EvyjKh8.i', idx[:H] + b''.join(recs) + tail)

# ---- equipment (TMR ABS Ring, STMR AL-Type Magic Cannon) ---------------------
def equip(x):
    i = x['J1YX9kmM']
    if i == '409017200':
        y = dict(x); y['Pn5w9dfh'] = '41'; y['T8xMDAZ4'] = '41'; return y
    if i == '316004200':
        y = dict(x); y['9NBV1XCS'] = '243'; return y
    return x
raw, n = edit_lines(os.path.join(SRC, 'native/mst/Ver392_S67QEJsz.dat'), 'J1YX9kmM', equip); report['equip'] = n
for d in ['native/mst/Ver391_S67QEJsz.dat', 'native/mst/Ver392_S67QEJsz.dat']: write(d, raw)

# ---- text -------------------------------------------------------------------
NAME = {'MST_ABILITY_NAME_' + i: k['name'] for i, k in K.items()}
DESC = {'MST_ABILITY_SHORTDESCRIPTION_' + i: k['desc'] for i, k in K.items()}
LBD = {'MST_LIMITBURST_DESCRIPTION_100012007': 'Deal partial unmitigated damage to all enemies and reduce own DEF and SPR'}
def caret(src, mapping, dest):
    lines = open(os.path.join(SRC, src), 'rb').read().decode('utf-8').split('\n'); seen = set(); out = []
    for l in lines:
        key = l.split('^', 1)[0]
        if key in mapping:
            out.append('%s^%s^%s' % (key, mapping[key], mapping[key])); seen.add(key)
        else:
            out.append(l)
    missing = [k for k in mapping if k not in seen]
    if missing:   # append new keys before the trailing empty line
        add = ['%s^%s^%s' % (k, mapping[k], mapping[k]) for k in missing]
        if out and out[-1] == '': out = out[:-1] + add + ['']
        else: out += add
    write(dest, '\n'.join(out).encode('utf-8')); return len(seen), len(missing)
def nd(src, mapping, dest):
    lines = open(os.path.join(SRC, src), 'rb').read().decode('utf-8').split('\n'); seen = set(); out = []
    for l in lines:
        if l.strip():
            x = json.loads(l)
            if x['key'] in mapping:
                x['v'] = [mapping[x['key']]] * len(x['v']); seen.add(x['key']); l = J(x)
        out.append(l)
    for k in mapping:
        if k not in seen:
            out.insert(len(out) - (1 if out and out[-1] == '' else 0), J({'key': k, 'v': [mapping[k], mapping[k]]}))
    write(dest, '\n'.join(out).encode('utf-8')); return len(seen)
report['txt name'] = caret('native/localized_texts/en/Ver252_eSB5Ry3E.dat', NAME, 'native/localized_texts/en/Ver252_eSB5Ry3E.dat')
report['txt desc'] = caret('native/localized_texts/en/Ver269_8GJBzdQV.dat', DESC, 'native/localized_texts/en/Ver269_8GJBzdQV.dat')
report['txt lb'] = caret('native/localized_texts/en/Ver231_EUsG7rlQ.dat', LBD, 'native/localized_texts/en/Ver231_EUsG7rlQ.dat')
report['nd name'] = nd('static/text_decoded/F_TEXT_ABILITY_NAME.ndjson', NAME, 'static/text_decoded/F_TEXT_ABILITY_NAME.ndjson')
report['nd desc'] = nd('static/text_decoded/F_TEXT_ABILITY_EXPLAIN_SHORT.ndjson', DESC, 'static/text_decoded/F_TEXT_ABILITY_EXPLAIN_SHORT.ndjson')
report['nd lb'] = nd('static/text_decoded/F_TEXT_LIMIT_BURST_DES.ndjson', LBD, 'static/text_decoded/F_TEXT_LIMIT_BURST_DES.ndjson')
print(json.dumps(report, indent=1))
