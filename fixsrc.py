import glob, re, sys

SOL  = re.compile(r'\\begin\{sol\}.*?\\end\{sol\}', re.S)
SUB  = re.compile(r'(\\(?:begin|end)\{)subexercises\}')
ITEM = re.compile(r'^(?![ \t]*\\begin\{)([^\n]*\S[^\n]*)\n(?=[ \t]*\\item\b)', re.M)

files = [f for pat in sys.argv[1:] for f in glob.glob(pat, recursive=True)]
if not files:
    sys.exit("No matching .tex files found.")

for p in files:
    with open(p, encoding='utf-8', newline='') as fh:
        old = fh.read()
    nl = '\r\n' if '\r\n' in old else '\n'   # keep the file's line endings
    s = old.replace('\r\n', '\n')
    s = SOL.sub(lambda m: SUB.sub(r'\1subsolutions}', m.group()), s)
    s = ITEM.sub(r'\1\n\n', s)
    new = s.replace('\n', nl)
    if new != old:
        with open(p, 'w', encoding='utf-8', newline='') as fh:
            fh.write(new)
        print("changed:", p)