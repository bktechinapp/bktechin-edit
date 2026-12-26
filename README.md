# BKTECHIN Edit Sistemi

Dikey reklam filmi (1080×1920, 30 fps) ve statik kreatif (1080×1350) üreten kod tabanlı kurgu sistemi. Görseller Blender'da sıfırdan modellenir, müzik ve efektler sentezlenir; hazır stok ya da telifli müzik kullanılmaz.

## Stil kuralları
1. **Vurgu kelimesi = görüntü.** Her cümlede tek kelime dev ve kalın, gerisi ince ve küçük. O kelime ekranda somut bir şeye karşılık gelir.
2. **Üç zemin, sırayla:** kâğıt → vurgu rengi → siyah. Aynı zemin art arda gelmez.
3. **Tek renk.** Obje ve insan siyah-beyaz, arkasında düz renkli form (`.sun`). Renk `engine/film.css` içindeki `--vurgu`.
4. **Kelime, söylendiği anda gelir.** `data-w` saniyeleri seslendirmeyle eşlenir; kelime bulanıktan netleşir.
5. **Geçiş savrulur.** Çıkan sahne 0,17 sn'de hızlanır, giren 0,42 sn'de yavaşlayarak oturur. Kesimler 120 BPM vuruşuna (0,5 sn katları) denk gelir.
6. **Tek hikâye, tek obje.** Açılıştaki obje sonda geri döner. Akış: kanca (≤2,5 sn) → gerilim → kanıt → ters köşe → sistem → dönüş → imza.
7. Kanıtlanamayan rakam, garanti ya da sahte yorum yazılmaz. Sağlık tanıtımı mevzuatı yayından önce kontrol edilir.

## Yapı
| Yol | İş |
|---|---|
| `engine/film.js`, `film.css` | Zaman çizelgesi, tipografi, kamera, geçişler |
| `engine/ses.py` | Müzik + efekt; efektler sahnedeki olaylara kendiliğinden oturur |
| `engine/render.py` | Önizleme, film, afiş çıktısı |
| `3d/` | Obje kütüphanesi: diş ünitesi, diş, implant |
| `projeler/<ad>/` | `index.html` (film), `afis.html` (statik), `media/`, `cikti/` |

## Kullanım
```bash
pip install playwright numpy scipy pillow scikit-image bpy
```
```bash
python3 engine/render.py kare projeler/bos-koltuk 1.8,4.4,10.9
```
```bash
python3 engine/render.py film projeler/bos-koltuk
```
```bash
python3 engine/render.py afis projeler/bos-koltuk
```
Yeni film: `projeler/bos-koltuk` klasörünü kopyala, sahneleri değiştir. Sahne ve katman öznitelikleri `engine/film.js` başında yazılı.
