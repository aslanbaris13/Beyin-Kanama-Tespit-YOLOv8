# Hata Analizi Notları
## Baseline Model — Brain Hemorrhage Detection

---

## False Positive (FP) Örnekleri
> Model "kanama var" dedi, etiket yok veya kutu eşleşmedi.

**FP-1**
Model beyin dokusundaki parlak hiperdens bölgeyi IVH olarak tespit etmiştir; ancak bu görüntüde ground truth etiketi bulunmamaktadır. Görsel incelemede söz konusu bölgenin gerçek bir kanama olabileceği düşünülmekte olup bu vakanın veri setindeki eksik etiket sorunundan kaynaklandığı değerlendirilmektedir.

**FP-2**
FP-1 ile aynı hastaya ait ardışık bir CT kesitinde model yine IVH tespiti yapmıştır; etiket bulunmamaktadır. Her iki vakanın da aynı lezyonun farklı kesitlerini yansıttığı ve eksik etiket kaynaklı sahte FP olduğu değerlendirilmektedir.

**FP-3**
Model beynin üst kısmında kafatası-doku sınırını SAH olarak işaretlemiştir; oysa gerçek kanamaların tamamı görüntünün merkezi bölgesinde etiketlenmiştir. Model doğru sınıfı tahmin etmeye çalışmış ancak lokalizasyon tamamen hatalıdır — bu durum modelin SAH'a özgü yayılım paternini henüz yeterince öğrenemediğini göstermektedir.

**FP-4**
Model iki tahmin üretmiştir: birinci tahmin (FP:IPH) gerçek lezyonun uç kısmını kapsıyor ancak IoU eşiğini geçemediğinden FP sayılmıştır — bu bir lokalizasyon hatasıdır. İkinci tahmin (FP:SAH) ise kafatası kenarındaki yapıyı yanlış sınıflandırmıştır.

**FP-5**
Etiket bulunmayan bu görüntüde model beynin her iki yanındaki kafatası kemiğini SDH olarak yorumlamış ve iki büyük hatalı kutu üretmiştir. Model kemik-beyin sınırını subdural kanama ile karıştırmış, sağlıklı bir bireyi hasta olarak göstermiştir.

**FP-6**
Görüntüde gerçek bir EDH lezyonu mevcuttur ancak model aynı bölgeyi yanlış sınıfla (IPH) ve yetersiz örtüşmeyle tespit etmiştir. Ek olarak beyin ortasındaki hiperdens küçük yapıyı IVH olarak işaretlemiş, bu bölgede etiket bulunmamaktadır. Model lezyonun varlığını hissetmiş fakat sınıf ayrımı ve lokalizasyon başarısız olmuştur.

---

## False Negative (FN) Örnekleri
> Etiket var, model kaçırdı veya kutu eşleşmedi.

**FN-1**
Görüntüde büyük bir IPH etiketi mevcuttur; model bu bölgedeki lezyonları IVH ve SAH olarak parça parça tespit etmiştir. Modelin tahminleri lezyon bölgesiyle örtüşmesine rağmen GT kutusunun geniş kapsamı nedeniyle IoU eşiği aşılamamış ve FN olarak değerlendirilmiştir. Bu vaka etiket kalitesinin model başarımını doğrudan etkilediğini açıkça göstermektedir.

**FN-2**
Görüntüde sol tarafta küçük bir IPH lezyonu etiketlenmiş, model bu lezyonu kaçırmıştır. Buna karşın model sağ tarafta etiketlenmemiş ancak benzer görünümlü bir yapıyı IPH olarak tespit etmiştir. Bu vaka hem model hatasını (sol lezyonu kaçırma) hem de veri seti hatasını (sağ lezyonun etiketlenmemesi) aynı anda barındırmaktadır.

**FN-3**
Sol alt köşede kafatası kenarına yapışık küçük bir EDH lezyonu etiketlenmiştir; model bu görüntüde hiçbir tahmin üretmemiştir. Lezyonun küçük boyutu ve kafatası kenarına olan yakınlığı modelin tespiti tamamen atlamasına neden olmuştur — bu durum modelin küçük periferik lezyonlardaki yetersizliğini ortaya koymaktadır.

**FN-4**
Orta hatta uzanan dar ve uzun bir SAH etiketi mevcuttur; model bu lezyonu kaçırmış, yakın bölgede farklı bir sınıfla (IPH) tahmin yapmıştır. SAH'ın ince ve yayılımcı yapısı modelin dikdörtgen kutu tahminiyle örtüşmemektedir. Ayrıca modelin işaretlediği bölgede de görsel olarak şüpheli bir alan bulunmakta olup eksik etiket ihtimali göz ardı edilemez.

**FN-5**
Model EDH lezyonunu doğru sınıfla ve doğru konumda tespit etmiştir; ancak tahmin kutusunun GT kutusundan biraz daha uzun olması nedeniyle IoU = 0.447 çıkmış ve 0.5 eşiğinin hemen altında kalarak FN sayılmıştır. Bu vaka aslında modelin başarılı bir tespitine karşılık gelmekte olup yalnızca IoU eşiği nedeniyle hatalı sınıflandırılmaktadır.

**FN-6**
Model EDH sınıfını doğru tahmin etmiş ancak gerçek lezyonun bulunduğu sol üst bölge yerine sol alt bölgede çok küçük bir kutu üretmiştir. Lokalizasyon tamamen hatalıdır; model doğru sınıfı öğrenmiş fakat lezyonun konumunu belirleyememiştir.

---

## Genel Bulgular

- FP vakalarının büyük çoğunluğu **eksik etiket** kaynaklıdır — görüntüde kanama olmasına rağmen etiket bulunmamaktadır. Bu durum modelin precision değerini yapay olarak düşürmektedir.
- FN vakalarında model çoğunlukla lezyonun **varlığını hissetmiş** ancak lokalizasyon veya sınıf tayininde başarısız olmuştur.
- **Küçük ve periferik lezyonlar** (EDH, SAH) modelin en çok zorlandığı vaka türleridir.
- **IoU eşiği** bazı vakalarda modeli haksız yere cezalandırmaktadır (FN-5: IoU=0.447).
- Veri seti etiket kalitesi, model başarımının önündeki en büyük engeldir.
