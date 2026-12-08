# Tur 27 - Gemini cevabi (model: gemini-3-flash-preview)

Selam Oğuzhan, Claude'un "erişilebilirlik" uyarısı yerinde ama 18 Aralık'a kadar sadece "hata" olan kısımları düzeltmeliyiz.

1. **"★ 0.0" Veri Hatasını Gizle:** Puanı olmayan filmlerde 0.0 görünmesi uygulamanın bozuk olduğu hissini veriyor; arama sayfasındaki "5 oy altı gizle" kuralını detay sayfasına da hemen eklemeliyiz. Rakipler (IMDb, Letterboxd) puanı olmayan filmleri gizleyerek kullanıcı güvenini koruyor. Kazanç: Profesyonel görünüm ve güven. Tık veya öge karmaşası yaratmaz.
**Yarar:** Estetik temizlik. **Zorluk:** Kolay. **Risk:** Yok.

2. **%200 Yazı Boyutu ve Taşma Kontrolü:** 45+ kullanıcılar için %130 yaygındır ancak %200'de alt menü (nav) ve ruh hali butonları üst üste binip tıklanamaz hale gelebilir. Rakipler bu durumda dikey listeye döner; bizde de butonların taşma riskini kodda `flex-wrap` ile kontrol etmek yeterli olacaktır. Kazanç: Erişilebilirlik ve kapsayıcılık. Tık sayısı değişmez.
**Yarar:** Herkese uygunluk. **Zorluk:** Orta. **Risk:** Tasarımın kayması.

3. **Kontrast ve WCAG Standartları:** Mevcut mor zemin üzerindeki gri yazılar (~6.8:1) WCAG AA (4.5:1) standardının üzerinde; 45+ kullanıcılar için renklerle oynamaya gerek yok. Rakiplerde (JustWatch) reklamlar okunurluğu bozarken, Filmoda'nın sadeliği bu derdi zaten çözüyor. Kazanç: Göz yorgunluğunu önleme. Ekrana yeni bir yük getirmez.
**Yarar:** Okunurluk garantisi. **Zorluk:** Kolay. **Risk:** Yok.

4. **18 Aralık Öncesi Sürüm Notu Stratejisi:** Sadece "★ 0.0" düzeltmesini v68 sürümüne ekleyip, notuna "Görsel veri hataları giderildi" yazmalıyız. Diğer yazı tipi iyileştirmelerini yayından sonraya bırakmak, Google incelemesi sırasında istikrarı korumak adına daha güvenlidir. Kazanç: Yayın onayı için kanıt. Karmaşıklık değişmez.
**Yarar:** Onay şansı. **Zorluk:** Kolay. **Risk:** Yok.

5. **Gereksiz "Kontrol Edildi" Satırını Çıkar:** Claude'un bahsettiği kaynak satırındaki teknik notu silmek ekranı bir satır daha ferahlatır. JustWatch bu bilgiyi verir ama kullanıcı "verinin ne zaman geldiğiyle" değil, "doğruluğuyla" ilgilenir. Kazanç: Sadelik ve alan kazanımı. Ekranda bir öge eksilir, sadelik artar.
**Yarar:** Estetik ferahlık. **Zorluk:** Kolay. **Risk:** Yok.
