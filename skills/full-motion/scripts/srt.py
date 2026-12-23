# files/words.md (short times) -> .srt, 7 words max per cue, new cue after each sentence. Usage: srt.py <project> <end_s>
import re, sys, pathlib
P = pathlib.Path(sys.argv[1]); end = float(sys.argv[2])
w = [(float(r[2]), r[3].strip()) for r in (l.split('|') for l in open(P / 'files/words.md') if re.match(r'\| [0-9]', l))]
cues, cur = [], []
for t, x in w:
    cur.append((t, x))
    if len(cur) >= 7 or x[-1] in '.!?': cues.append(cur); cur = []
if cur: cues.append(cur)
ts = lambda s: f"{int(s // 3600):02}:{int(s % 3600 // 60):02}:{s % 60:06.3f}".replace('.', ',')
out = [f"{k + 1}\n{ts(c[0][0])} --> {ts(cues[k + 1][0][0] if k + 1 < len(cues) else end)}\n{' '.join(x for _, x in c)}\n" for k, c in enumerate(cues)]
slug = P.name
(P / 'output' / f'{slug}.srt').write_text('\n'.join(out)); print('srt ok', len(cues), 'cues')
