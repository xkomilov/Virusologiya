# Qo'lda yozilgan matn faylini spec JSON ga o'giradi (matn generatsiyasi emas, faqat format).
import sys, json, re
sys.path.insert(0, '/tmp/claude-0/s/229761382856/scratchpad')
from refs import REFS
def emit(s, out):
    keys = s.pop('keys'); order = []
    def sub(m):
        nums = []
        for k in m.group(1).split(','):
            k = k.strip()
            if k not in keys: raise SystemExit(f"{s['number']}: noma'lum kalit {k}")
            if k not in order: order.append(k)
            nums.append(order.index(k) + 1)
        return '[' + ', '.join(map(str, sorted(nums))) + ']'
    for sec in s['sections']:
        sec['content'] = [re.sub(r'\{([A-Z0-9, ]+)\}', sub, p) for p in sec['content']]
    s['references'] = [REFS[k] for k in order]
    json.dump(s, open(f"{out}/{s['number']:03d}.json", 'w'), ensure_ascii=False, indent=1)
out = sys.argv[1]
for f in sys.argv[2:]:
    s = None
    for line in open(f):
        line = line.strip()
        if not line: continue
        if line.startswith('@'):
            if s: emit(s, out)
            n, title = line[1:].split(' ', 1)
            s = {'number': int(n), 'title': f'{n}. {title}', 'sections': [], 'keys': set(REFS)}
        elif line.startswith('## '):
            s['sections'].append({'heading': line[3:], 'content': []})
        else:
            s['sections'][-1]['content'].append(line)
    if s: emit(s, out)
