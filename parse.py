import pandas as pd, re, json

SRC = 'D:\Desktop\DSA\dsa-tracker-src\scripts\DSA Tracker.xlsx'
xl = pd.ExcelFile(SRC)

SKIP = {'Daily Solving  ', 'Sheet1', 'Two Pointers', 'Sorting   ', 'Math  Geometry  '}

def clean(x):
    if x is None: return ''
    s = str(x).strip()
    if s.lower() in ('nan','none',''): return ''
    return re.sub(r'\s+',' ',s)

def slugify(title):
    t = title
    t = re.sub(r'\(\s*\d+\s*\)','',t)          # remove (78) style LC numbers
    t = re.sub(r'\bLC\s*#?\s*\d+\b','',t,flags=re.I)
    t = t.replace('&',' and ')
    t = t.lower()
    t = re.sub(r"[^a-z0-9]+",'-',t)
    t = re.sub(r'-+','-',t).strip('-')
    return t

def extract_lc(title):
    m = re.search(r'\(\s*(\d+)\s*\)', title)
    if m: return m.group(1)
    return ''

def strip_lc_from_title(title):
    return re.sub(r'\s*\(\s*\d+\s*\)\s*$','',title).strip()

def norm_diff(x):
    s = clean(x).lower()
    if not s: return ''
    if 'easy' in s: return 'Easy'
    if 'med' in s: return 'Medium'
    if 'hard' in s: return 'Hard'
    return ''

# header keyword -> field
def map_cols(headers):
    m = {}
    for i,h in enumerate(headers):
        hl = clean(h).lower()
        if not hl: continue
        if hl.startswith('problem'): m.setdefault('problem',i)
        elif hl in ('lc','lc#','lc #','lc number') or (hl.startswith('lc') and ('#' in hl or 'number' in hl)): m.setdefault('lc',i)
        elif 'sub' in hl and 'pattern' in hl: m.setdefault('subpattern',i)
        elif hl in ('pattern','master pattern','major pattern','pattern family','pattern group','pattern category','pattern '): m.setdefault('pattern',i)
        elif hl.startswith('pattern'): m.setdefault('pattern',i)
        elif hl in ('problems','problem name','problem'): m.setdefault('problem',i)
        elif 'difficulty' in hl: m.setdefault('difficulty',i)
        elif 'optimal' in hl or ('time' in hl and 'complex' in hl) or hl=='optimal tc': m.setdefault('tc',i)
        elif 'technique' in hl or 'approach' in hl or 'insight' in hl: m.setdefault('technique',i)
    return m

def find_header(df):
    # row containing 'problem' and ('pattern' or 'subpattern')
    for r in range(min(3, df.shape[0])):
        cells = [clean(c).lower() for c in df.iloc[r].tolist()]
        joined = ' | '.join(cells)
        if 'problem' in joined and ('pattern' in joined):
            return r
    return 0

topics = []
for s in xl.sheet_names:
    if s in SKIP: continue
    df = pd.read_excel(SRC, sheet_name=s, header=None)
    if df.shape[0] < 2: continue
    hr = find_header(df)
    headers = df.iloc[hr].tolist()
    cm = map_cols(headers)
    if 'problem' not in cm:
        print('!! no problem col in', repr(s), '->', [clean(h) for h in headers]); continue
    data = df.iloc[hr+1:]
    rows = []
    last_pat, last_sub = '', ''
    for _, r in data.iterrows():
        prob = clean(r.iloc[cm['problem']]) if cm['problem'] < len(r) else ''
        if not prob: continue
        if prob.lower() in ('problem','problems','problem name'): continue
        pat = clean(r.iloc[cm['pattern']]) if 'pattern' in cm and cm['pattern']<len(r) else ''
        sub = clean(r.iloc[cm['subpattern']]) if 'subpattern' in cm and cm['subpattern']<len(r) else ''
        if pat: last_pat = pat
        else: pat = last_pat
        if 'subpattern' in cm:
            if sub: last_sub = sub
            else: sub = last_sub
        diff = norm_diff(r.iloc[cm['difficulty']]) if 'difficulty' in cm and cm['difficulty']<len(r) else ''
        tc = clean(r.iloc[cm['tc']]) if 'tc' in cm and cm['tc']<len(r) else ''
        tech = clean(r.iloc[cm['technique']]) if 'technique' in cm and cm['technique']<len(r) else ''
        lc = clean(r.iloc[cm['lc']]) if 'lc' in cm and cm['lc']<len(r) else ''
        if not lc: lc = extract_lc(prob)
        title = strip_lc_from_title(prob)
        if len(title) < 2: continue
        rows.append({
            'name': title,
            'pattern': pat or 'General',
            'sub': sub,
            'difficulty': diff,
            'tc': tc,
            'technique': tech,
            'lc': lc,
            'slug': slugify(title),
        })
    if not rows: 
        print('!! no rows in', repr(s)); continue
    topics.append({'topic': clean(s), 'rows': rows})

# Print summary
total = 0
for t in topics:
    diffs = sum(1 for r in t['rows'] if r['difficulty'])
    tcs = sum(1 for r in t['rows'] if r['tc'])
    print(f"{t['topic']:<22} q={len(t['rows']):<4} diff={diffs:<4} tc={tcs}")
    total += len(t['rows'])
print('TOTAL TOPICS:', len(topics), 'TOTAL QUESTIONS:', total)

with open('data.json','w',encoding='utf-8') as f:
    json.dump(topics, f, ensure_ascii=False)
