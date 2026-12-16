#!/usr/bin/env python3
"""docs/haberler.json değiştiğinde çalıştırın: python3 bulten_statik.py

Bülten haberlerini docs/bulten.html içine düz HTML olarak yazar. Böylece Google
haberleri sayfanın kendi kodunda görür; sayfa açılınca betik haberler.json'dan
en güncel listeyi yine yükler.
"""
import html, json, os, re, sys

KOK = os.path.dirname(os.path.abspath(__file__))
SAYFA = os.path.join(KOK, 'docs', 'bulten.html')
VERI = os.path.join(KOK, 'docs', 'haberler.json')
AY = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']
e = lambda s: html.escape(str(s or ''), quote=True)


def tarih(t):
    m = re.match(r'^(\d{4})-(\d{2})-(\d{2})$', t or '')
    return f'{int(m[3])} {AY[int(m[2]) - 1]} {m[1]}' if m else ''


def kart(h):
    kat = h.get('kategori') or 'Haber'
    sinif = ' mevzuat' if re.search('mevzuat', kat, re.I) else ''
    link = h.get('link') or ''
    a = (f'<a href="{e(link)}" target="_blank" rel="noopener nofollow">Kaynak: {e(h.get("kaynak") or "bağlantı")} '
         f'<span aria-hidden="true">↗</span></a>') if link.startswith('https://') else ''
    return (f'<article class="hb"><div class="ust"><span class="kat{sinif}">{e(kat)}</span>'
            f'<time datetime="{e(h.get("tarih"))}">{e(tarih(h.get("tarih")))}</time></div>'
            f'<h3>{e(h.get("baslik"))}</h3><p>{e(h.get("ozet"))}</p>{a}</article>')


def main():
    d = json.load(open(VERI, encoding='utf-8'))
    L = sorted([h for h in d.get('haberler', []) if h and h.get('baslik')],
               key=lambda h: str(h.get('tarih')), reverse=True)
    s = open(SAYFA, encoding='utf-8').read()
    ic = ''.join(kart(h) for h in L) or '<p class="m">Şu an gösterilecek haber yok.</p>'
    s, n = re.subn(r'(<div class="hab" id="hab">).*?(</div>\n)', lambda m: m[1] + ic + m[2], s, count=1, flags=re.S)
    if n != 1:
        sys.exit('bulten.html içinde id="hab" bulunamadı')
    g = f'Son güncelleme: {tarih(d.get("guncel"))}' if d.get('guncel') else ''
    s = re.sub(r'(<p class="m" id="bGuncel">)[^<]*(</p>)', lambda m: m[1] + e(g) + m[2], s, count=1)
    open(SAYFA, 'w', encoding='utf-8').write(s)
    print(f'{len(L)} haber bulten.html içine yazıldı')


if __name__ == '__main__':
    main()
