# Lets engine-linux render 16:9: Chrome's encoder may cut a wide frame in other slices than the first one (valid H.264).
# Idempotent. With SHORT_LOOSE_SLICES=1 the slice-layout check is skipped; frame count and full decodes still run.
import sys, pathlib
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/root/.claude/skills/short-editing/engine-linux/short.mjs')
s = p.read_text()
if 'SHORT_LOOSE_SLICES' in s: print('already patched'); sys.exit(0)
a = "else if (c !== lay) return `frame ${frames - 1} has slices ${c}, not ${lay}`;"
b = "if (cur && lay !== null && cur.join() !== lay) return"
if s.count(a) != 1 or s.count(b) != 1: print('engine changed: patch not applied'); sys.exit(1)
p.with_suffix('.mjs.orig').write_text(s)
s = s.replace(a, a.replace('c !== lay)', 'c !== lay && !process.env.SHORT_LOOSE_SLICES)'))
s = s.replace(b, b.replace('!== lay)', '!== lay && !process.env.SHORT_LOOSE_SLICES)'))
p.write_text(s); print('patched')
