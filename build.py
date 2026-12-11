#!/usr/bin/env python3
"""Liva Gümrükleme web sitesi: evrak sorgu dosyalarını üretir.

kaynak/data.json   : {"guncel": ISO, "k": [[liste, firma, plaka, evrak, durum, alan, alanFirma, tarih, [form adları], özetbeyan?], ...]}
kaynak/formlar/    : teslim formu görüntüleri (data.json'daki adlarla)
kaynak/tuz.txt     : form dosya adlarını gizlemek için gizli metin (ilk çalıştırmada üretilir)

Çıktı docs/ altına yazılır (GitHub Pages docs klasöründen yayınlar):
docs/e/<anahtar>.json : bir plakaya ya da özetbeyana ait evraklar
docs/f/<ad>.jpg       : form görüntüleri, tahmin edilemeyen adlarla
docs/e/guncel.json    : son güncelleme zamanı
"""
import hashlib, json, os, re, secrets, shutil, sys

KOK = os.path.dirname(os.path.abspath(__file__))
KAYNAK, DOCS = os.path.join(KOK, 'kaynak'), os.path.join(KOK, 'docs')
BIBER = 'liva-evrak-1'  # sitedeki sorgu koduyla aynı olmalı

def kod(s):
    """Sitedeki kod() ile aynı: büyük harf, sadece harf-rakam, O→0, I/L→1."""
    s = str(s or '').upper().replace('İ', 'I').replace('ı', 'I')
    s = re.sub(r'[^A-Z0-9]', '', s.translate(str.maketrans('ÇĞÖŞÜ', 'CGOSU')))
    return s.replace('O', '0').replace('I', '1').replace('L', '1')

def anahtar(s):
    return hashlib.sha256((BIBER + ':' + kod(s)).encode()).hexdigest()[:20]

def main():
    tuz_yolu = os.path.join(KAYNAK, 'tuz.txt')
    if not os.path.exists(tuz_yolu):
        open(tuz_yolu, 'w').write(secrets.token_hex(24))
    tuz = open(tuz_yolu).read().strip()
    d = json.load(open(os.path.join(KAYNAK, 'data.json'), encoding='utf-8'))
    for alt in ('e', 'f'):
        shutil.rmtree(os.path.join(DOCS, alt), ignore_errors=True)
        os.makedirs(os.path.join(DOCS, alt))
    gruplar, eksik = {}, 0
    for r in d['k']:
        formlar = []
        for ad in (r[8] if len(r) > 8 else []):
            kay = os.path.join(KAYNAK, 'formlar', ad)
            if not os.path.exists(kay):
                eksik += 1
                continue
            yeni = hashlib.sha256((tuz + ad).encode()).hexdigest()[:24] + '.jpg'
            hedef = os.path.join(DOCS, 'f', yeni)
            if not os.path.exists(hedef):
                shutil.copyfile(kay, hedef)
            formlar.append(yeni)
        satir = {'l': r[0], 'fi': r[1], 'p': r[2], 'ev': r[3], 'd': r[4], 'a': r[5], 'af': r[6], 't': r[7], 'f': formlar}
        anahtarlar = {anahtar(r[2])} if len(kod(r[2])) >= 4 else set()
        if len(r) > 9 and len(kod(r[9])) >= 8:
            anahtarlar.add(anahtar(r[9]))
        for a in anahtarlar:
            gruplar.setdefault(a, []).append(satir)
    for a, l in gruplar.items():
        json.dump(l, open(os.path.join(DOCS, 'e', a + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump({'guncel': d.get('guncel', '')}, open(os.path.join(DOCS, 'e', 'guncel.json'), 'w'))
    antrepo_listesi(d, tuz)
    print(f'{len(d["k"])} kayıt, {len(gruplar)} sorgu dosyası, {len(os.listdir(os.path.join(DOCS, "f")))} form, {eksik} eksik form')

def antrepo_listesi(d, tuz):
    """Antrepoya özel tam liste: docs/<gizli klasör>/liste.json. Klasör adı kaynak/antrepo-yol.txt'de."""
    yol_dosya = os.path.join(KAYNAK, 'antrepo-yol.txt')
    if not os.path.exists(yol_dosya):
        open(yol_dosya, 'w').write('antrepo-' + secrets.token_hex(6))
    yol = open(yol_dosya).read().strip()
    hedef = os.path.join(DOCS, yol)
    os.makedirs(hedef, exist_ok=True)
    yil = int(str(d.get('guncel', ''))[:4] or 0) or None
    ay_son = int(str(d.get('guncel', ''))[5:7] or 0) or 12
    satirlar = []
    for r in d['k']:
        m = re.match(r'(\d{1,2})\.(\d{1,2})', str(r[0]))
        ay = ''
        if m and yil:
            a = int(m.group(2))
            ay = f'{yil - 1 if a > ay_son else yil}-{a:02d}'
        formlar = [hashlib.sha256((tuz + ad).encode()).hexdigest()[:24] + '.jpg'
                   for ad in (r[8] if len(r) > 8 else []) if os.path.exists(os.path.join(KAYNAK, 'formlar', ad))]
        satirlar.append([str(x or '') for x in r[:8]] + [formlar, ay])
    json.dump({'guncel': d.get('guncel', ''), 'k': satirlar}, open(os.path.join(hedef, 'liste.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, separators=(',', ':'))
    sablon = os.path.join(KOK, 'antrepo.html')
    shutil.copyfile(sablon, os.path.join(hedef, 'index.html'))
    json.dump({"name": "Liva Antrepo Evrak", "short_name": "Liva Evrak", "start_url": "./", "scope": "./", "display": "standalone",
               "background_color": "#003f44", "theme_color": "#003f44",
               "icons": [{"src": "../logo/icon-192.png", "sizes": "192x192", "type": "image/png"},
                         {"src": "../logo/icon-512.png", "sizes": "512x512", "type": "image/png"}]},
              open(os.path.join(hedef, 'manifest.json'), 'w'), ensure_ascii=False)
    print('antrepo sayfası: /' + yol + '/')

if __name__ == '__main__':
    sys.exit(main())
