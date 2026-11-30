# Tur 19 - Gemini cevabi (model: gemini-3-flash-preview)

Selam Oğuzhan, Claude'un "Aile" modu tespiti çok yerinde. Çocukların karşısına yanlışlıkla yetişkin animesi çıkarmak "Filmoda" güvenini sarsar; hemen sadeleştirelim.

**1. Sadece "Aile" Etiketine Geç:** Claude'a katılıyorum, "Animasyon" (16) etiketini ana sorgudan çıkarıp sadece "Aile" (10751) etiketini bırakalım. TMDB'de *Spider-Verse* gibi kaliteli animasyonlar zaten "Aile" etiketine sahip, ancak *Sausage Party* veya *Akira* gibi yetişkin işleri bu etiketi taşımaz. (Yarar: Güvenli içerik, Zorluk: Kolay, Risk: Yok).

**2. Yaş Sınırı (Certification) Filtresi EKLEME:** TMDB'de Türkiye için yaş sınırı verisi çok eksik; bu filtreyi eklersek birçok kaliteli yerli ve yabancı filmi "verisi yok" diye eleriz. Etiket bazlı gitmek, Filmoda'nın "sunucusuz ve hafif" yapısına daha uygun ve yeterince güvenli. (Yarar: Geniş havuz, Zorluk: Kolay, Risk: Veri eksikliği nedeniyle film kaybetme).

**3. Yedek Yolu (oneriBasit) Güncelle:** Ana sorgu hata verdiğinde çalışan yedek kodda da "Aile" seçimi için "Suç" ve "Savaş" etiketlerini yasaklılar listesine ekleyelim. Şu anki yedek yol çok gevşek, API takılırsa ailece izlenmeyecek bir film önerebilir. (Yarar: Her koşulda güvenlik, Zorluk: Kolay, Risk: Yok).

**4. "Neden" Cümleleri Kalsın:** Aile modunda ruh halinin havuzu değiştirmemesi bir sorun değil, çünkü öncelik "güvenli film" bulmakta. Sabit "neden" cümlelerini değiştirmek için kod karmaşası eklemeyelim; mevcut haliyle "camura dönmeden" işini yapıyor. (Yarar: Sadelik, Zorluk: Orta, Risk: Gereksiz kod karmaşası).

**5. Uygulama İlkeleri Analizi:** Rakipler (Netflix vb.) bunu karmaşık yaş profilleriyle çözüyor, biz sadece etiketle çözerek sadeliği koruyoruz. Bu değişiklik kullanıcının "çocuğumla ne izlesem" derdini "kötü sürprizsiz" çözer; ekrana sıfır tık ve sıfır öge ekler. Kazanç: Ebeveyn memnuniyeti "belirsiz" değil, "yüksek" olacaktır. (Zorluk: Çok Kolay, Risk: Yok).

**Özet:** 4 Aralık öncesi bu 1-2 satırlık mantık değişikliğini yapmalısın. Görsel hiçbir şey değişmeyecek ama öneri kalitesi "Jobs-vari" bir titizliğe ulaşacak.
