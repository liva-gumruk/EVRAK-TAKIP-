# Liva Gümrükleme web sitesi

- `docs/` GitHub Pages ile yayınlanan site (Settings → Pages → Branch: main, klasör: /docs).
- `kaynak/data.json` + `kaynak/formlar/`: evrak listesi ve teslim formları. `python3 build.py` çalıştırınca `docs/e` ve `docs/f` yeniden üretilir.
- Sayfaların kaynağı `site_kaynak.html`. Düzenledikten sonra `python3 sayfa_uret.py` çalıştırın: `docs/index.html` (ana sayfa), `docs/bolu.html` (Bolu sayfası) ve İngilizceleri `docs/en.html`, `docs/en-bolu.html` üretilir. `docs/` içindeki bu dört dosyayı elle düzenlemeyin.
- İletişim bilgileri `site_kaynak.html` içinde `TEL`, `MAIL`, `WHATSAPP` satırında.
