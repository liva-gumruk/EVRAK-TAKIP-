# Liva Gümrükleme web sitesi

- `docs/` GitHub Pages ile yayınlanan site (Settings → Pages → Branch: main, klasör: /docs).
- `kaynak/data.json` + `kaynak/formlar/`: evrak listesi ve teslim formları. `python3 build.py` çalıştırınca `docs/e` ve `docs/f` yeniden üretilir.
- İletişim bilgileri `docs/index.html` içinde `TEL`, `MAIL`, `WHATSAPP` satırında.
- `docs/haberler.json` değişince `python3 bulten_statik.py` çalıştırın: haberler `docs/bulten.html` içine düz HTML olarak yazılır (Google için).
