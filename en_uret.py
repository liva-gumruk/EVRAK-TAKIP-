# docs/index.html (Türkçe) değiştiğinde çalıştırın: python3 en_uret.py -> docs/en.html (İngilizce) yeniden üretilir
import re,sys
import os
KOK=os.path.dirname(os.path.abspath(__file__))
SRC=os.path.join(KOK,'docs','index.html'); DST=os.path.join(KOK,'docs','en.html')
s=open(SRC,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f'BEKLENMEYEN {c}x: {a[:70]}')
    s=s.replace(a,b)
# bülten bölümünü çıkar (Türkçe haberler)
i=s.index('<section class="band bulten" id="bulten">'); j=s.index('</section>',i)+len('</section>\n\n'); s=s[:i]+s[j:]
rep('<a href="#bulten">Bülten</a>','')
rep('<a href="#bulten">Dış Ticaret Bülteni</a><br>','')
# 3D saha hikâyesi yalnız Türkçe sayfada
i=s.index('<style>\n/* 3D saha'); j=s.index('</section>',i)+len('</section>\n'); s=s[:i]+s[j:]
i=s.index('<script>\n// 3D saha betiği'); j=s.index('</script>\n',i)+len('</script>\n'); s=s[:i]+s[j:]
# bülten betiğini çıkar
i=s.index("// dış ticaret bülteni: haberler.json'dan okunur"); j=s.index('// mobil menü\n',i); s=s[:i]+s[j:]
T=[
('aria-label="Ofis binamızın 3D çizimi; imleci binanın üstüne getirince adres görünür"','aria-label="3D drawing of our office building; hover over the building to see the address"'),
('<small>Yol tarifi için tıklayın</small>','<small>Click for directions</small>'),
('>İmleci binanın üstüne getirin<','>Hover over the building<'),
('<html lang="tr">','<html lang="en">'),
('<title>Liva Gümrükleme · İthalat, İhracat ve Gümrük Müşavirliği · Erenköy</title>','<title>Liva Customs · Import, Export and Customs Brokerage · Erenköy, Istanbul</title>'),
("content=\"Liva Gümrükleme, 2009'dan beri İstanbul Erenköy Gümrük Müdürlüğü'nde ithalat, ihracat, NCTS T1 ve araç uygunluk işlemlerini yürütür. Antrepo evrakınızı plakayla online sorgulayın.\"","content=\"Since 2009, Liva Customs has handled import, export, NCTS T1 and vehicle compliance procedures at Erenköy Customs, Istanbul. Temporary storage in Bolu and online document tracking.\""),
('<link rel="canonical" href="https://www.livagumrukleme.net/">','<link rel="canonical" href="https://www.livagumrukleme.net/en.html">'),
('<meta property="og:locale" content="tr_TR">','<meta property="og:locale" content="en_GB">'),
('<meta property="og:title" content="Liva Gümrükleme · Erenköy Gümrük Müşavirliği">','<meta property="og:title" content="Liva Customs · Customs Brokerage at Erenköy, Istanbul">'),
("<meta property=\"og:description\" content=\"2009'dan beri Erenköy Gümrük Müdürlüğü'nde ithalat, ihracat, NCTS T1 ve araç uygunluk işlemleri. Bolu'da geçici depolama. Antrepo evrakınızı plakayla sorgulayın.\">","<meta property=\"og:description\" content=\"Import, export, NCTS T1 and vehicle compliance at Erenköy Customs since 2009. Temporary storage in Bolu. Track your documents online.\">"),
('<meta property="og:url" content="https://www.livagumrukleme.net/">','<meta property="og:url" content="https://www.livagumrukleme.net/en.html">'),
('aria-label="Menüyü aç"','aria-label="Open menu"'),
('aria-label="Liva Gümrükleme ana sayfa"','aria-label="Liva Customs home"'),
('aria-label="Ana menü"','aria-label="Main menu"'),
('<a href="#hakkimizda">Hakkımızda</a><a href="#hizmetler">Hizmetlerimiz</a><a href="#bolu">Bolu Depomuz</a><a href="#ofis">Ofisimiz</a><a href="#iletisim">İletişim</a><a class="dil" href="en.html" lang="en" hreflang="en">EN</a><a class="c" href="#sorgu">Evrak Sorgula</a>',
 '<a href="#hakkimizda">About</a><a href="#hizmetler">Services</a><a href="#bolu">Bolu Depot</a><a href="#ofis">Office</a><a href="#iletisim">Contact</a><a class="dil" href="./" lang="tr" hreflang="tr">TR</a><a class="c" href="#sorgu"><span class="uz">Track Documents</span><span class="ks">Track</span></a>'),
('.nav nav a.dil{font-weight:700','.nav .ks{display:none}@media(max-width:400px){.nav .uz{display:none}.nav .ks{display:inline}}\n.nav nav a.dil{font-weight:700'),
("<span class=\"eyebrow\">2009'dan beri · İstanbul Erenköy Gümrüğü</span>","<span class=\"eyebrow\">Since 2009 · Erenköy Customs, Istanbul</span>"),
('<h1>Erenköy\'de ithalat ve ihracat <span>gümrüklemesi.</span></h1>','<h1>Import and export <span>clearance at Erenköy.</span></h1>'),
("Liva Gümrükleme 2009'dan beri Erenköy Gümrük Müdürlüğü'nde mükellef. Beyannamenizi hazırlayıp tescil ediyor, muayeneyi ve NCTS T1'i gümrükte yerinde takip ediyoruz. Antrepodan gelen evrakınızı kayda alıp teslim edene kadar ofisimizde saklıyoruz.","Liva Customs has been registered at Erenköy Customs since 2009. We prepare and register your declarations and follow inspections and NCTS T1 on site at the customs office. Documents sent by the bonded warehouse are logged and kept at our office until they are collected."),
('>Evrakımı Sorgula<','>Track My Documents<'),
('>Teklif İsteyin<','>Request a Quote<'),
('<h2>Evrak Sorgula</h2>','<h2>Document Tracking</h2>'),
('<p>Alıcı firmanın adını yazın, evraklarınızı görün. Aracın plakasını da eklerseniz evrakınız tam teyit edilir; teslim alan kişi ve imzalı form da görünür.</p>','<p>Enter the consignee company name to see your documents. Add the vehicle plate to fully confirm them and to view the recipient and the signed delivery form.</p>'),
('<span>Alıcı firma</span>','<span>Consignee company</span>'),
('placeholder="Faturadaki firma adı"','placeholder="Name on invoice"'),
('<span>Plaka <em>(teyit için)</em></span>','<span>Vehicle plate <em>(to confirm)</em></span>'),
('<button class="btn t">Sorgula</button>','<button class="btn t">Search</button>'),
('<li>Alıcı firma adıyla, plakayla teyitli</li><li>İmzalı teslim formu görüntüsü</li><li>7/24, üyelik gerekmez</li>','<li>By consignee name, confirmed by plate</li><li>Signed delivery form image</li><li>24/7, no sign-up needed</li>'),
('Liste pazartesi ile cumartesi arası 13.00 ve 18.00\'de güncellenir.','The list is updated at 13:00 and 18:00, Monday to Saturday.'),
('<p class="not">Kişisel veriler <a href="kvkk.html">KVKK Aydınlatma Metni</a> kapsamında işlenir.</p>','<p class="not">Personal data is processed under our <a href="kvkk.html" hreflang="tr">privacy notice (KVKK, in Turkish)</a>.</p>'),
('aria-label="Erenköy ofisimizden Bolu depomuza, Kapıkule, Sarp, Gürbulak ve Habur sınır kapılarına ve Mersin Limanı\'na uzanan rotalar"','aria-label="Routes from our Erenköy office to our Bolu depot, to the Kapıkule, Sarp, Gürbulak and Habur border gates and to Mersin Port"'),
("Erenköy'den işlemlerini yaptığımız yükleriniz; Bolu depomuz, sınır kapıları ve limanlar","Cargo we clear at Erenköy: our Bolu depot, border gates and ports"),
('aria-label="Rakamlarla Liva"','aria-label="Liva in numbers"'),
('<span>yılından beri gümrük müşavirliği</span>','<span>customs brokerage since</span>'),
("<span>Gümrük Müdürlüğü'nde her gün sahada</span>","<span>on site at the customs office every day</span>"),
('<b>İthalat ve ihracat</b><span>tek elden gümrükleme</span>','<b>Import and export</b><span>clearance from one team</span>'),
('<b>7/24 online</b><span>evrak sorgulama</span>','<b>24/7 online</b><span>document tracking</span>'),
('<span class="eyebrow">Hakkımızda</span>','<span class="eyebrow">About us</span>'),
('<h2>2009\'dan beri Erenköy Gümrüğü\'nde mükellefiz</h2>','<h2>Registered at Erenköy Customs since 2009</h2>'),
('Liva Dış Ticaret ve Lojistik 2009\'da gümrük müşavirliğine başladı. Bir yükün gümrük işi bize geldiğinde, çekiş ya da çıkış tamamlanana kadar takibi bizde kalır.','Liva Dış Ticaret ve Lojistik started customs brokerage in 2009. Once a shipment\'s customs work comes to us, we follow it until release or exit.'),
("İstanbul Anadolu Yakası'nın en yoğun gümrüklerinden biri olan Erenköy Gümrük Müdürlüğü'nde mükellef olarak; ithalat ve ihracat beyannamelerini, muayene ve kontrol süreçlerini, transit evraklarını ve antrepo işlemlerini her gün yerinde takip ediyoruz. Gümrük ve dış ticaret mevzuatındaki değişiklikleri her gün izliyoruz.","Registered at Erenköy Customs, one of the busiest customs offices on Istanbul's Asian side, we follow import and export declarations, inspections and controls, transit documents and warehouse procedures on site every day. We check changes to customs and foreign trade legislation every day."),
("Antrepodan gelen her evrakı kayda alıyor, teslim ettiğimiz her evrakın imzalı formunu saklıyoruz. Müşterilerimiz evrakın durumunu bu sitede firma adı ve plakayla sorgulayabiliyor.","We log every document that arrives from the bonded warehouse and keep the signed form for every document we hand over. Customers can check a document\'s status on this site with the company name and plate."),
('<b>Hız</b><span>Beyanname, muayene ve çekiş adımlarını aynı gün takip ederiz.</span>','<b>Speed</b><span>We follow declaration, inspection and release on the same day.</span>'),
('<b>Güven</b><span>Her işlemin sonucunu size bildiririz.</span>','<b>Trust</b><span>We report the outcome of every step to you.</span>'),
('<b>Mevzuat hâkimiyeti</b><span>Resmî Gazete\'deki gümrük ve dış ticaret değişikliklerini her gün okuruz.</span>','<b>Regulatory expertise</b><span>We read customs and foreign trade changes in the Official Gazette every day.</span>'),
('<b>Kayıt ve şeffaflık</b><span>Evrakınız nerede, kimde, ne zaman teslim edildi; hepsi kayıtlı ve sorgulanabilir.</span>','<b>Records and transparency</b><span>Where your documents are, who holds them and when they were delivered: all recorded and searchable.</span>'),
('<span class="eyebrow">Hizmetlerimiz</span>','<span class="eyebrow">Our services</span>'),
('<h2>Erenköy\'de yürüttüğümüz gümrük işlemleri</h2>','<h2>Customs services we handle at Erenköy</h2>'),
('<p class="sub">Karayolu, denizyolu, havayolu ve demiryoluyla gelen ve giden yükünüzün gümrük işlemlerini aynı ekip yürütür.</p>','<p class="sub">One team handles customs for your road, sea, air and rail shipments, inbound and outbound.</p>'),
('<h3>İhracat Gümrüklemesi</h3><p>İhracat beyannamesini hazırlar, tescil eder, muayene ve çıkış işlemlerini sonuna kadar takip ederiz.</p><ul><li>İhracat beyannamesi ve tescil</li><li>Fatura, ATR, EUR.1 ve menşe evrakı kontrolü</li><li>Muayene, yükleme ve kapanış takibi</li></ul>',
 '<h3>Export Clearance</h3><p>We prepare and register the export declaration and follow inspection and exit procedures to the end.</p><ul><li>Export declaration and registration</li><li>Invoice, A.TR, EUR.1 and origin document checks</li><li>Inspection, loading and closing follow-up</li></ul>'),
('<h3>İthalat Gümrüklemesi</h3><p>Yükünüz gümrüğe vardığında işlemleri sizin adınıza yürütürüz. Vergi ve masrafları beyannameden önce hesaplayıp size bildiririz.</p><ul><li>İthalat beyannamesi, GTİP ve vergi hesabı</li><li>Ordino, antrepo ve ardiye işlemleri</li><li>Muayene, kontrol belgeleri ve çekiş</li></ul>',
 '<h3>Import Clearance</h3><p>When your cargo reaches customs we act on your behalf. We calculate duties and costs before the declaration and send them to you.</p><ul><li>Import declaration, HS code and duty calculation</li><li>Delivery order, warehouse and storage procedures</li><li>Inspection, control documents and release</li></ul>'),
('<p>Yeni Bilgisayarlı Transit Sistemi NCTS Faz 5 üzerinden ihracat T1 beyanlarınızı yazar ve tescil ederiz.</p><ul><li>İhracat T1 beyanı ve tescili</li><li>Güzergâh ve çıkış gümrüğü kontrolü</li><li>T1 düzeltme ve kapatma takibi</li></ul>',
 '<p>We prepare and register your export T1 declarations in the New Computerised Transit System, NCTS Phase 5.</p><ul><li>Export T1 declaration and registration</li><li>Route and office of exit checks</li><li>T1 amendment and closing follow-up</li></ul>'),
('<h3>Araç Uygunluk</h3><p>Erenköy\'de araç uygunluk işlemlerinizi belgeleriniz önceden kontrol edilerek, ilk başvuruda sonuçlanacak şekilde yürütürüz.</p><ul><li>Gerekli belgelerin listesi ve ön kontrolü</li><li>Başvuru ve gümrük takibi</li><li>Eksik ve hatalı işlemlerin düzeltilmesi</li></ul>',
 '<h3>Vehicle Compliance</h3><p>We handle your vehicle compliance procedures at Erenköy, checking your documents in advance so they are approved on the first application.</p><ul><li>List and pre-check of required documents</li><li>Application and customs follow-up</li><li>Correction of missing or incorrect procedures</li></ul>'),
('<h3>Antrepo ve Evrak Takibi</h3><p>Antrepodan gelen ATR, fatura ve orijinal evraklarınız ofisimizde saklanır; kime, ne zaman teslim edildiği imzalı formuyla kayıtlı.</p><ul><li>Kuryeyle gelen evrakın günlük kaydı</li><li>İmzalı teslim formu arşivi</li><li>Plakayla 7/24 online sorgu</li></ul>',
 '<h3>Warehouse Document Tracking</h3><p>Your A.TR, invoices and original documents from the warehouse are kept at our office; who received them and when is recorded with a signed form.</p><ul><li>Daily log of documents arriving by courier</li><li>Archive of signed delivery forms</li><li>24/7 online tracking</li></ul>'),
('<h3>Karayolu, Denizyolu, Havayolu, Demiryolu</h3><p>Dört taşıma şeklinin hepsinde gümrükleme yaparız.</p><ul><li>TIR ve parsiyel yükler</li><li>Konteyner ve liman işlemleri</li><li>Hava kargo ve demiryolu gönderileri</li></ul>',
 '<h3>Road, Sea, Air and Rail</h3><p>We clear shipments for all four modes of transport.</p><ul><li>Full truck and groupage loads</li><li>Container and port procedures</li><li>Air cargo and rail shipments</li></ul>'),
('<h3>Dış Ticaret Danışmanlığı</h3><p>İşlemden önce GTİP, vergi ve izin durumunu kontrol eder, ceza ya da gecikme riski varsa size yazarız.</p><ul><li>GTİP tespiti ve vergi oranı değerlendirmesi</li><li>İzin, belge ve mevzuat kontrolü</li><li>Düzeltme dilekçeleri ve yazışmalar</li></ul>',
 '<h3>Foreign Trade Consulting</h3><p>Before the transaction we check the HS code, duties and permits, and tell you in writing if there is a risk of a penalty or delay.</p><ul><li>HS code classification and duty rate review</li><li>Permit, document and regulation checks</li><li>Amendment petitions and correspondence</li></ul>'),
('<h3>Nakliyat Sigortası</h3><p>Emtia ve taşıma sigortası poliçelerinizde aracılık ederiz.</p><ul><li>Emtia ve taşıma sigortası</li><li>Poliçe ve belge takibi</li><li>Hasar durumunda yönlendirme</li></ul>',
 '<h3>Cargo Insurance</h3><p>We act as intermediary for your cargo and transport insurance policies.</p><ul><li>Goods and transport insurance</li><li>Policy and document follow-up</li><li>Guidance in case of damage</li></ul>'),
('<span class="eyebrow">Bolu Gümrük Müdürlüğü · Geçici Depolama İşletmemiz</span>','<span class="eyebrow">Bolu Customs · Our temporary storage facility</span>'),
("<h2>Bolu'da kendi geçici depolama yerimiz: Star Geçici Depolama</h2>","<h2>Our own temporary storage in Bolu: Star Geçici Depolama</h2>"),
("Bolu Gümrük Müdürlüğü'ne bağlı Star Geçici Depolama yerinin işletmesini Liva olarak biz yürütüyoruz. Yükünüz Bolu'da gümrük gözetiminde bekler. Boşaltma, depolama ve gümrük işlemlerini aynı ekip yürütür.","Liva operates Star Geçici Depolama, a temporary storage facility under Bolu Customs. Your cargo waits in Bolu under customs supervision. One team handles unloading, storage and customs."),
("<li>Bolu Gümrük Müdürlüğü'ne bağlı geçici depolama yeri işletmeciliği</li><li>Gümrük gözetiminde güvenli depolama</li>","<li>Temporary storage facility operation under Bolu Customs</li><li>Secure storage under customs supervision</li>"),
('<li>Boşaltma, yükleme ve stok takibi</li>','<li>Unloading, loading and stock tracking</li>'),
('<li>Depodan çekişe kadar gümrük işlemleri tek elden</li>','<li>Customs procedures from storage to release by one team</li>'),
('<li>İstanbul–Ankara güzergâhı üzerinde</li>','<li>On the Istanbul–Ankara route</li>'),
('<b>Bolu Gümrük Müdürlüğü</b>','<b>Bolu Customs Directorate</b>'),
('<span>Gümrük kodu</span>','<span>Customs code</span>'),
('<span>Bağlı olduğu</span>','<span>Regional directorate</span>'),
('<span>Doğu Marmara Gümrük ve Dış Ticaret Bölge Müdürlüğü</span>','<span>East Marmara Customs and Foreign Trade Regional Directorate</span>'),
('<span>Adres</span><span>Organize Sanayi Bölgesi, D100 Karayolu, 14030 Bolu</span><span>Telefon</span>','<span>Address</span><span>Organised Industrial Zone, D100 Highway, 14030 Bolu</span><span>Phone</span>'),
(">Star Geçici Depolama'yı İnceleyin<",">Visit Star Geçici Depolama<"),
('>Bolu Gümrüğü Yol Tarifi<','>Directions to Bolu Customs<'),
('>Bolu İçin Bilgi Alın<','>Ask About Bolu<'),
('title="Bolu Gümrük Müdürlüğü konumu"','title="Bolu Customs location"'),
('<span class="eyebrow">Nasıl çalışıyoruz</span>','<span class="eyebrow">How we work</span>'),
('<h2>Gümrükleme dört adımda ilerler</h2>','<h2>Customs clearance in four steps</h2>'),
('<p class="sub">Her adım bittiğinde size haber veririz.</p>','<p class="sub">We let you know when each step is done.</p>'),
('<b>Bilgi ve evrak</b><span>Fatura, çeki listesi ve taşıma bilgilerinizi iletirsiniz; eksikleri baştan söyleriz.</span>','<b>Details and documents</b><span>You send the invoice, packing list and transport details; we flag anything missing up front.</span>'),
('<b>Beyanname</b><span>GTİP, vergi ve belgeler kontrol edilir, beyanname hazırlanıp tescil edilir.</span>','<b>Declaration</b><span>HS codes, duties and documents are checked; the declaration is prepared and registered.</span>'),
("<b>Gümrük ve muayene</b><span>Muayene, kontrol ve onay süreçleri Erenköy'de yerinde takip edilir.</span>","<b>Customs and inspection</b><span>Inspection, control and approval are followed on site at Erenköy.</span>"),
('<b>Teslim ve kayıt</b><span>Yükünüz yola çıkar; evraklar imzalı formla teslim edilir ve kayda geçer.</span>','<b>Delivery and records</b><span>Your cargo moves on; documents are handed over with a signed form and recorded.</span>'),
('<span class="eyebrow">Ofisimiz ve İletişim</span>','<span class="eyebrow">Our office and contact</span>'),
("<h2>Erenköy Gümrüğü'ne dakikalar mesafedeyiz</h2>","<h2>Minutes from Erenköy Customs</h2>"),
('>Yol Tarifi Al<','>Get Directions<'),
('>Hemen Arayın<','>Call Us<'),
('>WhatsApp ile Yazın<','>Message on WhatsApp<'),
('title="Liva Gümrükleme ofis konumu"','title="Liva Customs office location"'),
('<h2>Bir sonraki yükünüz için fiyat alın.</h2>','<h2>Get a quote for your next shipment.</h2>'),
('İthalat ya da ihracat yükünüzü anlatın, işlemleri ve masrafı birlikte çıkaralım.','Tell us about your import or export shipment and we will work out the steps and costs with you.'),
('>Bize Ulaşın<','>Contact Us<'),
("Liva Dış Ticaret ve Lojistik Ltd. Şti.<br>2009'dan beri gümrük müşavirliği<br>","Liva Dış Ticaret ve Lojistik Ltd. Şti.<br>Customs brokerage since 2009<br>"),
('<b>Hızlı erişim</b><a href="#hakkimizda">Hakkımızda</a><br><a href="#hizmetler">Hizmetlerimiz</a><br><a href="#bolu">Bolu Geçici Depolama</a><br><a href="#ofis">Ofisimiz</a><br><a href="#sorgu">Evrak Sorgula</a>','<b>Quick links</b><a href="#hakkimizda">About</a><br><a href="#hizmetler">Services</a><br><a href="#bolu">Bolu Temporary Storage</a><br><a href="#ofis">Office</a><br><a href="#sorgu">Document Tracking</a><br><a href="./" hreflang="tr">Türkçe</a>'),
('<b>İletişim</b>Ziyabey','<b>Contact</b>Ziyabey'),
('Tüm hakları saklıdır. · <a href="kvkk.html">KVKK Aydınlatma Metni</a>','All rights reserved. · <a href="kvkk.html" hreflang="tr">Privacy notice (Turkish)</a>'),
('aria-label="WhatsApp ile yazın"','aria-label="Message us on WhatsApp"'),
('aria-label="Teslim formu"','aria-label="Delivery form"'),
('aria-label="Fotoğraf"','aria-label="Photo"'),
# slider metinleri
('["foto/bolu-gumruk.jpg","Bolu Gümrük Müdürlüğü","Star Geçici Depolama yerimizin bağlı olduğu gümrük idaresi"],["foto/bolu-rampa.jpg","Yükleme rampaları","Star Geçici Depolama · Bolu"],["foto/bolu-depo.jpg","Depo girişi","Star Geçici Depolama · Bolu"]',
 '["foto/bolu-gumruk.jpg","Bolu Customs Directorate","The customs office supervising our Star Geçici Depolama facility"],["foto/bolu-rampa.jpg","Loading docks","Star Geçici Depolama · Bolu"],["foto/bolu-depo.jpg","Warehouse entrance","Star Geçici Depolama · Bolu"]'),
# betik metinleri
("`<span>Telefon</span><a","`<span>Phone</span><a"),
("`<span>Cep / WhatsApp</span><a","`<span>Mobile / WhatsApp</span><a"),
("`<span>Cep</span><a","`<span>Mobile</span><a"),
("`<span>E-posta</span><a","`<span>E-mail</span><a"),
("encodeURIComponent('Merhaba, Liva Gümrükleme web sitesinden yazıyorum.')","encodeURIComponent('Hello, I am writing from the Liva Customs website.')"),
("aria-label=\"Önceki\">‹</button><button class=\"ok i\" aria-label=\"Sonraki\">›</button><button class=\"kp\" aria-label=\"Kapat\">×</button>","aria-label=\"Previous\">‹</button><button class=\"ok i\" aria-label=\"Next\">›</button><button class=\"kp\" aria-label=\"Close\">×</button>"),
("aria-label=\"${esc(x[1])} fotoğrafını büyüt\"","aria-label=\"Enlarge photo: ${esc(x[1])}\""),
("aria-label=\"Önceki fotoğraf\">‹</button><button class=\"ok i\" aria-label=\"Sonraki fotoğraf\">›</button>","aria-label=\"Previous photo\">‹</button><button class=\"ok i\" aria-label=\"Next photo\">›</button>"),
("aria-label=\"${i+1}. fotoğraf\"","aria-label=\"Photo ${i+1}\""),
("B.setAttribute('aria-label','Menüyü aç')};","B.setAttribute('aria-label','Open menu')};"),
("B.setAttribute('aria-label',a?'Menüyü kapat':'Menüyü aç')","B.setAttribute('aria-label',a?'Close menu':'Open menu')"),
('["Bolu Depomuz",31.6,40.73,1]','["Our Bolu depot",31.6,40.73,1]'),
('["Mersin Limanı",34.63,36.8]','["Mersin Port",34.63,36.8]'),
('>Erenköy · Ofisimiz</text>','>Erenköy · Our office</text>'),
("$('guncel').textContent='Son güncelleme: '+t.toLocaleString('tr-TR',","$('guncel').textContent='Last updated: '+t.toLocaleString('en-GB',"),
("${esc(tam?x.p:maske(x.p))} · ${esc(x.l)} kuryesi","${esc(tam?x.p:maske(x.p))} · ${esc(kur(x.l))}"),
("<div class=\"m\">${esc(x.ev||'')}</div>${tam?'<span class=\"tey\">✓ Plaka ve firma eşleşti</span>':''}","<div class=\"m\">${esc(evr(x.ev))}</div>${tam?'<span class=\"tey\">✓ Plate and company matched</span>':''}"),
("${x.d==='T'?'Teslim edildi '+esc(x.t):'Ofisimizde'}","${x.d==='T'?'Delivered '+esc(x.t):'At our office'}"),
("`<div class=\"m\" style=\"grid-column:1/-1\">Teslim alan: ","`<div class=\"m\" style=\"grid-column:1/-1\">Received by: "),
(">Teslim formunu gör</button>",">View delivery form</button>"),
("return bos('Alıcı firmanın adını yazın (en az bir kelimesi 4 harf veya uzun olsun).')","return bos('Enter the consignee company name (at least one word of 4 or more letters).')"),
("return bos('Plakayı tam yazın ya da boş bırakın.')","return bos('Enter the full plate or leave it empty.')"),
("bos('Sorgulanıyor…');","bos('Searching…');"),
("return bos('Bu firma adına kayıt bulunamadı. Firma adını faturadaki gibi yazmayı deneyin ya da bize ulaşın.')","return bos('No records found for this company name. Try writing it as it appears on the invoice, or contact us.')"),
("`${F.length} evrak bulundu. Evrakınızı teyit etmek ve teslim bilgisini görmek için aracın plakasını da yazın.`","`${F.length} document(s) found. Add the vehicle plate to confirm your documents and see delivery details.`"),
("'Bu firma adına bu plakayla gelen evrak bulunamadı. Firmanın diğer evrakları aşağıda; plakayı kontrol edin.'","'No documents for this company arrived with this plate. The company\\'s other documents are listed below; please check the plate.'"),
("bos('Sorgu yapılamadı, internet bağlantınızı kontrol edip tekrar deneyin.')","bos('The search could not be completed. Check your internet connection and try again.')"),
("<p class=\"m\">${esc([x.p,'Teslim '+x.t,","<p class=\"m\">${esc([x.p,'Delivered '+x.t,"),
("alt=\"Taranmış teslim formu\"","alt=\"Scanned delivery form\""),
("<p class=\"m\">Büyütmek için forma dokunun.</p><button class=\"btn t\" id=\"kapat\">Kapat</button>","<p class=\"m\">Tap the form to enlarge it.</p><button class=\"btn t\" id=\"kapat\">Close</button>"),
]
for a,b in T: rep(a,b)
# kurye ve evrak türü çevirisi için yardımcılar
rep("const maske=p=>","const kur=l=>String(l||'').replace('Sabah','morning').replace('Öğlen','midday').replace('Akşam','evening')+' courier';\nconst evr=e=>String(e||'').replace(/Fatura/g,'Invoice').replace(/Sertifika/g,'Certificate').replace(/RENKLİ/g,'COLOUR').replace(/IMZASIZ/g,'UNSIGNED').replace(/\\bYOK\\b/g,'NONE').replace(/ORJ/g,'ORIG');\nconst maske=p=>")
open(DST,'w',encoding='utf-8').write(s)
# kalan Türkçe metin kontrolü (yorumlar ve özel adlar hariç)
b=re.sub(r'<style>.*?</style>','',s,flags=re.S); b=re.sub(r'//[^\n]*','',b); b=re.sub(r'/\*.*?\*/','',b,flags=re.S)
kal=set()
for m in re.finditer(r"[>'\"`]([^<>'\"`]*[çğıöşüÇĞİÖŞÜ][^<>'\"`]*)[<'\"`]",b):
    t=m.group(1).strip()
    if t and not re.search(r'Erenköy|Ataşehir|İstanbul|Ziyabey|Gürbulak|Kapıkule|Sülün|Atatürk|Eylül|Geçici|Gümrükleme|Türkçe|Dış Ticaret ve Lojistik|ÇĞİÖŞÜ|Ç:|toLocaleUpperCase|replace|Sabah|Öğlen|Akşam|RENKLİ|DUR|İ/g',t): kal.add(t[:90])
print('KALAN:',*sorted(kal),sep='\n  ')
