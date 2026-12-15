# Sayfaları üretir. site_kaynak.html'i düzenleyin, sonra: python3 sayfa_uret.py
#   docs/index.html  ana sayfa (Bolu bölümü yok, menüde Bolu sayfasına bağlantı)
#   docs/bolu.html   Bolu geçici depolama sayfası
#   docs/en.html, docs/en-bolu.html  İngilizce karşılıkları (en_uret.py ile çevrilir)
import os, re, subprocess, sys
KOK = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(KOK, 'docs')

def bolumler(s):
    out, i = [], 0
    while True:
        a = s.find('<section', i)
        if a < 0: return out
        b = s.index('</section>', a) + len('</section>')
        out.append((a, b, s[a:s.index('>', a) + 1])); i = b

def ana(s, bolu_sayfa):
    for a, b, bas in reversed(bolumler(s)):
        if 'id="bolu"' in bas: s = s[:a] + s[b:]
    return s.replace('href="#bolu"', f'href="{bolu_sayfa}"')

def bolu(s, ana_sayfa, en):
    for a, b, bas in reversed(bolumler(s)):
        if 'id="bolu"' not in bas and 'class="cta"' not in bas: s = s[:a] + s[b:]
    # 3D betikleri bu sayfada yok
    s = s.replace('<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>\n', '')
    for m in ['// 3D saha betiği', '// sanal ofis']:
        if m in s:
            i = s.rindex('<script>', 0, s.index(m)); j = s.index('</script>', i) + len('</script>'); s = s[:i] + s[j:]
    # ana sayfadaki öğeler bu sayfada yok: betik boş öğelerle sessizce geçsin
    s = s.replace("const $=id=>document.getElementById(id);", "const $=id=>document.getElementById(id)||document.createElement('div');", 1)
    s = s.replace("if(!matchMedia('(prefers-reduced-motion: reduce)').matches&&matchMedia('(min-width: 901px)').matches){const H=document.querySelector('.hero')", "if(document.querySelector('.hero')&&!matchMedia('(prefers-reduced-motion: reduce)').matches&&matchMedia('(min-width: 901px)').matches){const H=document.querySelector('.hero')", 1)
    s = s.replace('href="#bolu"', 'href="#"')
    s = re.sub(r'href="#([a-z][\w-]*)"', lambda m: f'href="{ana_sayfa}#{m.group(1)}"', s)
    s = s.replace('href="#"', f'href="{ana_sayfa}"')
    t = 'Bolu Temporary Storage · Liva Customs' if en else 'Bolu Geçici Depolama · Liva Gümrükleme'
    s = re.sub(r'<title>.*?</title>', f'<title>{t}</title>', s, count=1)
    ad = 'en-bolu.html' if en else 'bolu.html'
    s = re.sub(r'(<link rel="canonical" href="https://www\.livagumrukleme\.net/)[^"]*"', rf'\g<1>{ad}"', s)
    s = re.sub(r'(<meta property="og:url" content="https://www\.livagumrukleme\.net/)[^"]*"', rf'\g<1>{ad}"', s)
    if en: s = s.replace('class="dil" href="./"', 'class="dil" href="bolu.html"')
    else: s = s.replace('class="dil" href="en.html"', 'class="dil" href="en-bolu.html"')
    return s

tr = open(os.path.join(KOK, 'site_kaynak.html'), encoding='utf-8').read()
open(os.path.join(D, 'index.html'), 'w', encoding='utf-8').write(ana(tr, 'bolu.html'))
open(os.path.join(D, 'bolu.html'), 'w', encoding='utf-8').write(bolu(tr, './', False))
r = subprocess.run([sys.executable, os.path.join(KOK, 'en_uret.py')], capture_output=True, text=True)
if not os.path.exists(os.path.join(KOK, 'en_kaynak.html')) or 'BEKLENMEYEN' in r.stdout + r.stderr:
    sys.exit('en_uret.py hata verdi:\n' + r.stdout + r.stderr)
en = open(os.path.join(KOK, 'en_kaynak.html'), encoding='utf-8').read()
open(os.path.join(D, 'en.html'), 'w', encoding='utf-8').write(ana(en, 'en-bolu.html'))
open(os.path.join(D, 'en-bolu.html'), 'w', encoding='utf-8').write(bolu(en, 'en.html', True))
print('tamam: index.html, bolu.html, en.html, en-bolu.html')
