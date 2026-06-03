import json, re, hashlib
d = json.load(open('data.json', encoding='utf-8'))

NAME = {
 'Dyanmic Programmig':'Dynamic Programming','Prefix sum':'Prefix Sum','BackTracking':'Backtracking',
 'Heap':'Heap','Stack':'Stack','Merge Intervals':'Merge Intervals','Binary Search':'Binary Search',
 'Sliding Window':'Sliding Window','Bit Manipulation':'Bit Manipulation','Linked List':'Linked List',
 'Trees':'Trees','Graph':'Graph','Greedy':'Greedy','Trie':'Trie',
}
ICON = {
 'Dynamic Programming':'DP','Prefix Sum':'Σ','Backtracking':'⤺','Heap':'⩘','Stack':'≣',
 'Merge Intervals':'⇄','Binary Search':'�'+'',
 'Sliding Window':'◫','Bit Manipulation':'&','Linked List':'→','Trees':'⋔','Graph':'◉','Greedy':'$','Trie':'⌥',
}
def short_sub(s):
    if not s: return s
    # cut at first " (" or first sentence break for very long labels
    cut = re.split(r'\s\(|\.\s|  +', s)[0].strip()
    return cut if 3 <= len(cut) <= 60 else s[:60]

out=[]
for t in d:
    disp = NAME.get(t['topic'].strip(), t['topic'].strip())
    tslug = re.sub(r'[^a-z0-9]+','-',disp.lower()).strip('-')
    rows=[]
    for i,r in enumerate(t['rows']):
        rid = hashlib.md5(f"{tslug}|{r['name']}|{r['lc']}|{i}".encode()).hexdigest()[:10]
        rr = dict(r)
        rr['id']=rid
        rr['subShort']=short_sub(r['sub'])
        rows.append(rr)
    out.append({'topic':disp,'slug':tslug,'icon':ICON.get(disp,'#'),'rows':rows})

# order topics by question count desc for nicer layout? keep a curated order
ORDER=['Trees','Graph','Dynamic Programming','Prefix Sum','Bit Manipulation','Heap','Sliding Window',
       'Greedy','Backtracking','Stack','Linked List','Trie','Merge Intervals','Binary Search']
out.sort(key=lambda x: ORDER.index(x['topic']) if x['topic'] in ORDER else 999)
json.dump(out, open('final.json','w',encoding='utf-8'), ensure_ascii=False)
print('topics:',len(out),'questions:',sum(len(t['rows']) for t in out))
print('sample id check:', out[0]['rows'][0]['id'], out[0]['rows'][1]['id'])
