#!/usr/bin/env python3
"""Evrak Takip kayıtlarından sitenin evrak verisini yeniler (zamanlanmış görev bunu çalıştırır).

Kullanım:
  LIVA_TUZ=... LIVA_ANTREPO=antrepo-xxxx python3 guncelle.py plan  kayitlar.jsonl
      -> eksik form görüntülerini JSON olarak yazar: [{"ref": "f/0-34.jpg" | "<hex>", "hedef": "docs/f/<ad>.jpg"}, ...]
  LIVA_TUZ=... LIVA_ANTREPO=antrepo-xxxx python3 guncelle.py yaz   kayitlar.jsonl
      -> docs/e/*.json, docs/e/guncel.json, docs/<antrepo>/liste.json dosyalarını yeniden yazar

kayitlar.jsonl: Evrak Takip "evrak" koleksiyonundaki belgeler, her satırda {"id":..., "data":{...}}.
Tuz (gizli metin) ve antrepo klasör adı depoda tutulmaz; ortam değişkeniyle verilir.
"""
import datetime, hashlib, json, os, re, shutil, sys, unicodedata

KOK = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(KOK, 'docs')
BIBER = 'liva-evrak-1'
TZ = datetime.timezone(datetime.timedelta(hours=3))
GUN = 120  # son kaç günün kaydı yayınlansın


def kod(s):
    s = str(s or '').upper().replace('İ', 'I').replace('ı', 'I')
    s = re.sub(r'[^A-Z0-9]', '', s.translate(str.maketrans('ÇĞÖŞÜ', 'CGOSU')))
    return s.replace('O', '0').replace('I', '1').replace('L', '1')


DUR = {'LTD', 'STI', 'SIRKETI', 'AS', 'TIC', 'TICARET', 'SAN', 'SANAYI', 'VE', 'LOJ', 'LOJISTIK', 'TURKEY',
       'TURKIYE', 'TR', 'GALATA', 'HARICI', 'KG', 'IC', 'DIS', 'IHR', 'ITH', 'LTDSTI'}


def firma_kelimeleri(s):
    """Sitedeki JS ile birebir aynı: büyük harf, parantez içi atılır, Türkçe harfler sadeleşir, ekler (LTD, ŞTİ...) çıkar."""
    s = re.sub(r'\(.*?\)', ' ', str(s or '').upper().replace('i', 'I'))
    s = s.translate(str.maketrans('ÇĞİÖŞÜ', 'CGIOSU'))
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))
    s = re.sub(r'[^A-Z0-9]+', ' ', s).strip()
    return [t for t in s.split(' ') if len(t) >= 2 and t not in DUR and not t[0].isdigit()]


def firma_anahtarlari(firma):
    """Firma araması için: ilk kelimenin 4+ harfli başları ve 3+ harfli tüm kelimeler."""
    k = firma_kelimeleri(firma)
    out = set()
    if k:
        out.update(k[0][:n] for n in range(4, len(k[0]) + 1))
    out.update(t for t in k if len(t) >= 3)
    return {anahtar('F' + t) for t in out}


def anahtar(s):
    return hashlib.sha256((BIBER + ':' + kod(s)).encode()).hexdigest()[:20]


def kisalt(ad):
    """KVKK: teslim alanın soyadı sitede kısaltılır (Fatih Can -> Fatih C.)."""
    k = str(ad or '').split()
    if len(k) < 2:
        return ' '.join(k)
    son = next((c for c in k[-1] if c.isalpha()), '')
    return ' '.join(k[:-1]) + (' ' + son.upper() + '.' if son else '')


def ts(s):
    try:
        return datetime.datetime.fromisoformat(str(s).replace('Z', '+00:00')).astimezone(TZ)
    except Exception:
        return None


def kaynak_ad(ref):
    """Formun kaynak adı: 'f/0-34.jpg' -> 'f-0-34.jpg', hex asset id -> '<hex>.jpg'."""
    ref = str(ref or '').strip()
    if re.fullmatch(r'f/[\w.-]+\.(jpe?g|png)', ref):
        return ref.replace('/', '-')
    if re.fullmatch(r'[a-f0-9]{16,64}', ref):
        return ref + '.jpg'
    return None


def yayin_ad(tuz, ref):
    k = kaynak_ad(ref)
    return hashlib.sha256((tuz + k).encode()).hexdigest()[:24] + '.jpg' if k else None


def oku(yol):
    out = []
    for satir in open(yol, encoding='utf-8'):
        satir = satir.strip()
        if satir:
            o = json.loads(satir)
            if isinstance(o, dict) and isinstance(o.get('data'), dict):
                out.append(o)
    return out


def liste_ad(d):
    m = re.match(r'(\d{1,2})\.(\d{1,2})(?:\.\d{2,4})?\s*(SABAH|ÖĞLEN|OGLEN|AKŞAM|AKSAM)?', str(d.get('liste') or '').upper())
    if m:
        vakit = {'SABAH': 'Sabah', 'ÖĞLEN': 'Öğlen', 'OGLEN': 'Öğlen', 'AKŞAM': 'Akşam', 'AKSAM': 'Akşam'}.get(m.group(3) or '', '')
        return (f'{int(m.group(1)):02d}.{int(m.group(2)):02d} {vakit}').strip()
    t = ts(d.get('gelis')) or ts(d.get('teslimTs'))
    return t.strftime('%d.%m') if t else ''


def satirlar(kayitlar, tuz):
    simdi = datetime.datetime.now(TZ)
    out = []
    for k in kayitlar:
        d = k['data']
        gelis = ts(d.get('gelis')) or ts(d.get('teslimTs'))
        if gelis and (simdi - gelis).days > GUN:
            continue
        teslim = d.get('durum') == 'teslim'
        refs = []
        if teslim:
            refs = [d.get('resim')] + list(d.get('eski') or [])
        formlar = [a for a in (yayin_ad(tuz, r) for r in refs if r) if a]
        tt = ts(d.get('teslimTs')) if teslim else None
        ay = gelis.strftime('%Y-%m') if gelis else ''
        out.append({
            'liste': liste_ad(d), 'firma': str(d.get('firma') or ''), 'plaka': str(d.get('plaka') or ''),
            'evrak': str(d.get('evrak') or ''), 'durum': 'T' if teslim else 'E',
            'alan': str(d.get('teslimAlan') or '') if teslim else '', 'alanFirma': str(d.get('teslimFirma') or '') if teslim else '',
            'tarih': tt.strftime('%d.%m') if tt else '', 'formlar': formlar, 'refs': [r for r in refs if r],
            'ozet': str(d.get('ozet') or ''), 'ay': ay,
        })
    return out


def plan(kayitlar, tuz):
    eksik, gor = [], set()
    for s in satirlar(kayitlar, tuz):
        for ref in s['refs']:
            ad = yayin_ad(tuz, ref)
            if ad and ad not in gor and not os.path.exists(os.path.join(DOCS, 'f', ad)):
                gor.add(ad)
                eksik.append({'ref': ref, 'hedef': os.path.join('docs', 'f', ad)})
    print(json.dumps(eksik, ensure_ascii=False))


def yaz(kayitlar, tuz, antrepo):
    rows = satirlar(kayitlar, tuz)
    var = lambda a: os.path.exists(os.path.join(DOCS, 'f', a))
    guncel = datetime.datetime.now(TZ).replace(microsecond=0).isoformat()
    gruplar = {}
    for s in rows:
        satir = {'l': s['liste'], 'fi': s['firma'], 'p': s['plaka'], 'ev': s['evrak'], 'd': s['durum'],
                 'a': kisalt(s['alan']), 'af': s['alanFirma'], 't': s['tarih'], 'f': [a for a in s['formlar'] if var(a)]}
        # plaka dosyası: tam bilgi (teslim alan, form). Firma dosyası: yalnızca özet, plaka gizli; teslim bilgisi yok.
        if len(kod(s['plaka'])) >= 4:
            gruplar.setdefault(anahtar(s['plaka']), []).append(satir)
        p = re.sub(r'\s', '', s['plaka'])
        kisa = {'l': s['liste'], 'fi': s['firma'], 'p': (p[:2] + ' ••• ' + p[-2:]) if len(p) > 4 else '•••',
                'ev': s['evrak'], 'd': s['durum'], 't': s['tarih']}
        for a in firma_anahtarlari(s['firma']):
            gruplar.setdefault(a, []).append(kisa)
    e = os.path.join(DOCS, 'e')
    shutil.rmtree(e, ignore_errors=True)
    os.makedirs(e)
    for a, l in gruplar.items():
        json.dump(l, open(os.path.join(e, a + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump({'guncel': guncel}, open(os.path.join(e, 'guncel.json'), 'w'))
    hedef = os.path.join(DOCS, antrepo)
    os.makedirs(hedef, exist_ok=True)
    liste = [[s['liste'], s['firma'], s['plaka'], s['evrak'], s['durum'], s['alan'], s['alanFirma'], s['tarih'],
              [a for a in s['formlar'] if var(a)], s['ay']] for s in rows]
    json.dump({'guncel': guncel, 'k': liste}, open(os.path.join(hedef, 'liste.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, separators=(',', ':'))
    eksik = sum(1 for s in rows for a in s['formlar'] if not var(a))
    print(json.dumps({'kayit': len(rows), 'ofiste': sum(s['durum'] == 'E' for s in rows),
                      'sorgu_dosyasi': len(gruplar), 'eksik_form': eksik, 'guncel': guncel}, ensure_ascii=False))


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ('plan', 'yaz'):
        sys.exit(__doc__)
    tuz, antrepo = os.environ.get('LIVA_TUZ', ''), os.environ.get('LIVA_ANTREPO', '')
    if len(tuz) < 16 or not re.fullmatch(r'antrepo-[a-f0-9]{12}', antrepo):
        sys.exit('LIVA_TUZ ve LIVA_ANTREPO ortam değişkenleri eksik ya da hatalı')
    kayitlar = oku(sys.argv[2])
    if not kayitlar:
        sys.exit('kayıt okunamadı; yayın yapılmadı')
    plan(kayitlar, tuz) if sys.argv[1] == 'plan' else yaz(kayitlar, tuz, antrepo)


if __name__ == '__main__':
    main()
