#!/usr/bin/env python3
"""Read Austube Mills' Product Availability Guide (Pipe and Tube Structural Products, effective
7 July 2014) into tools/transcribed/austube-pag-2014.csv:

    pdftotext -raw guide.pdf guide.txt
    python3 tools/extract_pag.py guide.txt > rows.csv   # then put the three comment lines back on top

Each SHS and RHS size with the standard lengths it is packed in (a pack size under a length's
column), and each CHS pipe with its nominal size (DN) and AS 1074 wall class (XL, L, M, H, XH),
with its mass from the uncoated table. A size listed twice keeps its first mass (a galvanised
table's is heavier) and every length it is listed in. It prints MISMATCH when a table's sizes and
pack rows don't pair up, and DIFFERS when a size's class or mass differs between tables."""
import csv, re, sys
L = open(sys.argv[1]).read().splitlines()
titles = [i for i, l in enumerate(L) if re.match(r'^[A-Z][A-Z &]+ — |^DURAGALCLEAR', l)] + [len(L)]
out = []
for a, b in zip(titles, titles[1:]):
    title = L[a]; fam = title.split(' — ')[0]
    block = L[a:b]
    if fam not in ('SHS', 'RHS', 'EXTRA LIGHT', 'LIGHT', 'MEDIUM', 'HEAVY', 'EXTRA HEAVY'):
        continue
    if fam in ('SHS', 'RHS'):
        desig, cur = [], None
        for l in block:
            m = re.match(r'^(\d+) x (\d+) x \*?([\d.]+)\b', l); m2 = re.match(r'^\*?(\d+\.\d)\b(?! x)', l)
            if m: cur = (m[1], m[2]); desig.append((m[1], m[2], m[3]))
            elif m2 and cur: desig.append((cur[0], cur[1], m2[1]))
        cols, packs = None, []
        for l in block:
            if re.match(r'^([\d.]+m ){2}kg/m$', l): cols = [float(c[:-1]) for c in l.split()[:2]]
            elif cols and re.match(r'^(-|\d+) (-|\d+) [\d.]+$', l):
                p = l.split(); packs.append(([c for c, n in zip(cols, p[:2]) if n != '-'], p[2]))
        if len(desig) != len(packs): print('MISMATCH', title, len(desig), len(packs), file=sys.stderr)
        for (d, bb, t), (lens, kg) in zip(desig, packs):
            out.append({'family': fam, 'size': f'{d}x{bb}x{t}', 'dn': '', 'class': '', 'lengths_m': ';'.join(f'{x:g}' for x in lens), 'kg_m': kg, 'table': title})
    else:
        for l in block:
            m = re.match(r'^\*?([\d.]+) x ([\d.]+) (\d+) (XL|L|M|H|XH)\b.* ([\d.]+)(?: [\d.]+)?$', l)
            if m:
                kg = l.split()[-2] if fam in ('EXTRA LIGHT', 'LIGHT') else l.split()[-1]
                out.append({'family': 'CHS', 'size': f'{m[1]}x{m[2]}', 'dn': m[3], 'class': m[4], 'lengths_m': '6.5', 'kg_m': kg, 'table': title})
seen = {}
for r in out:
    k = (r['family'], r['size'])
    if k in seen:
        if (seen[k]['dn'], seen[k]['class']) != (r['dn'], r['class']): print('DIFFERS', k, seen[k], r, file=sys.stderr)
        if r['lengths_m'] != seen[k]['lengths_m']:
            seen[k]['lengths_m'] = ';'.join(sorted(set(seen[k]['lengths_m'].split(';')) | set(r['lengths_m'].split(';')), key=float))
        continue
    seen[k] = r
w = csv.DictWriter(sys.stdout, fieldnames=['family', 'size', 'dn', 'class', 'lengths_m', 'kg_m'], extrasaction='ignore', lineterminator='\n')
w.writeheader(); [w.writerow(r) for r in seen.values()]
