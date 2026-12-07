# Throneborn Mod Yapım Rehberi

Bir Throneborn modu tek bir metin dosyasıdır: `mod.json`. Kod yazmak gerekmez; oyunun içerik tablolarına "şunu ekle, şunu değiştir, şunu sil" dersin. Resim eklemek istersen dosyayı bir klasöre koyup zip'lersin. Bu rehber oyunun 2.4 sürümüne göre yazıldı.

İngilizce kısa başvuru: [MODDING.md](MODDING.md). Modunu Topluluk Modları listesine eklemek için: [CONTRIBUTING.md](CONTRIBUTING.md).

## Mod neleri değiştirebilir

- **Harita ve krallıklar:** yeni krallıklar (kültürler), renkleri, arazi türleri, haritadaki yerleri.
- **Şehir, kale ve köy adları**, her krallığın yerleşim düzeni.
- **Lordlar** (ilki kral olur) ve ordudaki askerlerin isimleri.
- **Asker ağacı:** her krallığın 6 basamaklı asker ağacı, statları, görünüşü, neye terfi ettiği. Haydutlar da.
- **Eşyalar:** silah, kalkan, zırh, miğfer, at, yay, tılsım. Yeni eşya ekleme, var olanı güçlendirme ya da silme.
- **Ticaret malları**, hangi arazinin ne ürettiği, şehir atölyeleri.
- **Tımar yapıları** (kendi köy, kale ve şehrinde inşa ettiklerin), yerleşimlerde görünen binalar.
- **Kahraman yetenek ağacı** ve lordların seviyeye göre teçhizatı.
- **Zincirleme hikâye görevleri:** bir görev bitince sıradaki başlar.
- **Resimler:** eşya ikonları, asker portreleri, yerleşim çizimleri.

Değiştiremediği şeyler: savaş kuralları, arayüz, yeni oyun mekaniği. Bunlar oyunun kodunda.

## Neye ihtiyacın var

1. Bir metin düzenleyici. Bilgisayarda [VS Code](https://code.visualstudio.com) ya da Notepad++ iyi gider, çünkü JSON hatalarını renkle gösterir.
2. JSON'u kontrol etmek için [jsonlint.com](https://jsonlint.com) gibi bir site. Dosyayı yapıştır, "Valid JSON" görmelisin.
3. Modu internete koyabileceğin bir yer (bkz. **Modu telefona yükleme**).
4. Oyunun yüklü olduğu bir Android telefon.

En kolay yol: [`template/benim_modum.zip`](template/benim_modum.zip) şablonunu ya da [`mods/sis_diyari.zip`](mods/sis_diyari.zip) örnek modunu aç, isimleri ve sayıları değiştir, yükle, dene.

## Mod dosyası ve klasörü

Resimsiz bir mod tek dosyadır: `benim_modum.json`. Resimli bir mod bir klasördür ve zip'lenir:

```
benim_modum/
  mod.json              ← modun kendisi (adı tam olarak mod.json olmalı)
  art/
    items/
      w_yildizkilic.png ← eşya ikonu (dosya adı = eşya kimliği)
    asker-sisdiyar.png  ← krallık seçim ekranındaki asker portresi
    yer-cone-city.png   ← koni çatılı krallıkların şehir çizimi
```

Zip'lerken `mod.json` zip'in en üstünde ya da tek bir klasörün içinde olabilir. `art/` klasörü yoksa ya da bir resim eksikse oyun kendi çizimini kullanır.

## mod.json'un başı (künye)

```json
{
  "id": "sis_diyari",
  "name": {"en": "Mistlands", "tr": "Sis Diyarı"},
  "author": "Adın",
  "version": "1.0",
  "format": 1,
  "description": {"en": "What it changes.", "tr": "Neyi değiştirdiği."},
  "world": {"seed": 4242},
  "replace": ["cultures", "places", "lord_names", "soldier_names"],
  "tables": { },
  "strings": { }
}
```

| Alan | Zorunlu mu | Ne işe yarar |
| --- | --- | --- |
| `id` | Evet | Modun kimliği. Sadece küçük harf, rakam ve `_`. Türkçe harf ve boşluk olmaz (`sis_diyari` olur, `Sis Diyarı` olmaz). Aynı kimlikle yeniden yüklersen eskisinin yerine geçer. |
| `name` | Evet | Mod listesinde görünen ad. Düz yazı ya da `{"en": ..., "tr": ...}`. |
| `author`, `version` | Hayır | Listede "yapan: ...  v1.0" olarak görünür. Modu güncellerken sürümü artır. |
| `format` | Hayır | Şimdilik hep `1`. |
| `description` | Hayır | Listede adın altındaki açıklama. |
| `world.seed` | Hayır | Bir sayı. Verirsen her yeni oyunda harita aynı şekilde çıkar. |
| `world.layout` | Hayır | Oyun 4.0 ve sonrası. Yerleşimleri krallığının bölgesinde sabit bir yere koyar: `{"Winterfell": [0.45, 0.42]}`. Sayılar bölgenin eninde ve boyunda 0 ile 1 arası oran. Verilmeyen yerleşimler eskisi gibi rastgele dağılır; denize düşen yer en yakın karaya kayar. Sabit `seed` ile kullan. |
| `replace` | Hayır | İçi önce tamamen boşaltılacak tablolar. Oyunun 16 krallığını silip kendi krallıklarını koymak için `cultures`, `places`, `lord_names`, `soldier_names` dördünü birlikte yaz. Sadece birkaç eşya ekleyen bir modda `replace` yazma. |
| `tables` | Hayır | Asıl içerik: tablo adı → satırlar. |
| `strings` | Hayır | Oyunda görünen bütün yazılar. |

## Satır kuralları (her tabloda aynı)

- **Yeni kimlik** yazarsan yeni satır eklenir.
- **Oyunda zaten olan kimlik** yazarsan sadece yazdığın alanlar değişir. `"w_axe": {"price": 300}` baltayı ucuzlatır, başka hiçbir şeyine dokunmaz.
- **`null`** yazarsan satır silinir: `"w_katana": null`. Bir alana `null` yazarsan o alan silinir.
- **`"inherit": "başka_kimlik"`** yazarsan satır o satırın kopyasıyla başlar, sen sadece farkları yazarsın: `"w_yildizkilic": {"inherit": "w_master", "price": 2600, "crit": 9}`.

Renkler `"#rrggbb"` biçiminde yazılır (`"#2f6b3a"` koyu yeşil). Harita hücreleri `[x, y]`. Birden fazla mod açıksa sırayla uygulanır; aynı şeyi değiştiren iki moddan sonra açılan kazanır.

## Tablolar

| Tablo | Kimlikler | Ne tutar |
| --- | --- | --- |
| `cultures` | krallık kimliği | Krallığın kendisi: harita yeri, renkler, arazi, asker teçhizatı, bonuslar |
| `places` | krallık kimliği | O krallığın şehir, kale ve köy adları |
| `lord_names` | krallık kimliği | Lord adları; ilki kral olur |
| `soldier_names` | krallık kimliği + `bandit` | Ordundaki askerlere verilen isimler |
| `troop_slots` | `inf1 inf2 arch1 arch2 cav1 cav2` | Bütün krallıkların asker ağacının temel statları |
| `troops` | `<krallık>_<basamak>` | Tek bir krallığın tek bir askerine özel değişiklik |
| `bandit_troops`, `bandit_look` | | Haydutlar ve görünüşleri |
| `items` | eşya kimliği | Silah, kalkan, zırh, miğfer, at, yay, tılsım |
| `goods`, `biome_goods` | | Ticaret malları ve her arazinin ürettiği mallar |
| `buildings` | `village castle city` | Yerleşimlerde görünen bina adları |
| `fief_buildings` | yapı kimliği | Kendi tımarında inşa edebildiğin yapılar |
| `workshops` | atölye kimliği | Şehir atölyeleri |
| `lord_gear` | | Lordların seviyeye göre teçhizatı |
| `skills` | yetenek kimliği | Kahraman yetenek ağacı |
| `quests` | adım kimliği | Hikâye görevleri |

### Krallıklar (`cultures`)

Harita 4×4 bir ızgaradır, her krallık bir hücreye oturur. Oyunun bir krallığını `inherit` ile kopyalayıp farklarını yaz. Kopyalanabilecek krallıklar: `brannoch nordvik vodrava altun aldren kalyros karayel tianlu castavera elvan zerdan hoshiro tazrit nehiran serab ratnapur`.

| Alan | Değer | Açıklama |
| --- | --- | --- |
| `grid` | `[x, y]`, 0-3 arası | Haritadaki hücresi. Her krallığa ayrı hücre ver. |
| `biome` | `snow forest grass olive steppe east arid desert jungle` | Arazi; ne ürettiğini de belirler |
| `color`, `color2`, `trim` | `"#rrggbb"` | Ana renk, ikinci renk, süs rengi |
| `skin` | `"#rrggbb"` | Ten rengi |
| `beards` | `["#rrggbb", ...]` | Sakal renkleri |
| `helm` | 3 miğfer görünüşü | Acemi, kıdemli, lord. Örn. `["kettle", "greathelm", "greathelm"]` |
| `w` | 5 silah görünüşü | Sırayla: 1. piyade, 2. piyade, okçular, 1. süvari, 2. süvari |
| `armor2` | `cloth mail lamellar plate` | Kıdemli askerlerin zırhı |
| `shield` | `kite round small_round oval tower none` | Kalkan şekli |
| `cav2` | `cav harch camel elephant` | Ağır süvari: atlı, atlı okçu, deve, fil |
| `style2` | `great` ya da `dual` | İsteğe bağlı: 2. piyade iki elli ya da çift silahlı |
| `deco` | örn. `["tabard"]` | Kıyafet süsleri; çatı tipini de belirler |
| `cav1_ranged` | `true` | 1. süvari de ok atar |
| `mods` | sayılar | `inf_hp inf_atk inf_armor arch_dmg arch_rng cav_hp cav_atk cav_armor cav_speed speed`. Eksi de olur. |
| `types` | örn. `["city", "castle", "village"]` | İsteğe bağlı yerleşim düzeni. İlki mutlaka `"city"`. Yazmazsan 1 şehir, 2 kale, 4 köy. |

Miğferler: `cap crest morion conehat kabuto tassel fur furspike onion spike nasal kettle greathelm hood turban aventail gilded pagri turbhelm wrap none`. Silahlar: `spear sword axe sabre katana bow crossbow lance`. Süsler: `tabard robe veil sash jewelry barearms plume sleeves furcollar longcoat braids backflag plaid`.

### Yerler, lordlar, asker isimleri

```json
"places": {"sisdiyar": ["Sisli Kale", "Ayazburç", "Kurtkayası", "Çamlık", "Dereboyu", "Kayın", "Sazlı"]},
"lord_names": {"sisdiyar": ["Kraliçe Ayla", "Bora", "Tolun", "Demir", "Yağmur"]},
"soldier_names": {"sisdiyar": ["Alp", "Barış", "Cem", "Doğu", "Eren", "Kaya", "Oğuz", "Selim"]}
```

`places` listesi yerleşim sayısı kadar olmalı (varsayılan 7: şehir, 2 kale, 4 köy, bu sırayla). Lord adları bütün modda tek olsun. Görevlerde yer ve lord adını aynen bu listedeki gibi yazacaksın.

### Askerler (`troop_slots`, `troops`)

Her krallığın 6 basamaklı ağacı var: `inf1 → inf2` (piyade), `arch1 → arch2` (okçu), `cav1 → cav2` (süvari). Askerin kimliği `<krallık>_<basamak>`, örn. `sisdiyar_arch2`. `troop_slots` herkesi, `troops` tek bir askeri değiştirir.

| Alan | Anlamı | Temel değer (inf1 / cav2) |
| --- | --- | --- |
| `hp` | Can | 45 / 84 |
| `atk` | Yakın dövüş hasarı | 6 / 13 |
| `armor` | Zırh | 1 / 5 |
| `ranged`, `range` | Ok hasarı, menzil | arch1: 7, 470 |
| `speed` | Savaşta hız | 72 / 145 |
| `cost`, `wage` | Toplama ücreti, günlük maaş | 12 / 165, 6 |
| `tier` | Basamak (1 ya da 2) | 1 / 2 |
| `look` | `{"weapon": "axe", "helmet": "fur", "armor": "mail", "shield": "round"}` | |
| `up` | Neye terfi ettiği; `""` = terfi yok | |

### Eşyalar (`items`)

Kimlik harfi: `w_` silah, `s_` kalkan, `a_` zırh, `h_` miğfer, `m_` at, `r_` yay, `t_` tılsım.

| Alan | Değer | Anlamı |
| --- | --- | --- |
| `slot` | `weapon shield armor helmet horse ranged trinket` | Nereye takılır |
| `price` | tam sayı | Fiyat |
| `atk armor hp crit dodge ranged` | tam sayı | Statlar; eksi olabilir |
| `spd` | ondalık, örn. `1.08` | Saldırı süresi: küçük = hızlı |
| `reach` | tam sayı | Uzun silah erişimi (mızrak 18) |
| `two` | `true` | İki elli |
| `speed` | ondalık | Sadece atlarda: haritada hız |
| `q` | 1-4 | Kalite: 4 efsanevi |
| `look` | görünüş adı | Silahta `sword axe spear greatsword katana...`, zırhta `cloth leather mail lamellar scale plate coat` |
| `coat`, `barding`, `cape` | | At rengi (`black white grey dun`), at zırhı, pelerin |

Oyun eşyaları: `w_short w_hatchet w_spear w_mace w_long w_sabre w_axe w_falchion w_hammer w_bastard w_glaive w_katana w_great w_greataxe w_master w_talon`, `s_buckler s_round s_oval s_kite s_heater s_tower s_lord`, `a_tunic a_gambeson a_leather a_coat a_mail a_lamellar a_scale a_plate a_royal`, `h_hood h_cap h_wrap h_nasal h_spike h_kettle h_crest h_great h_crown`, `m_pack m_palfrey m_steppe m_courser m_war m_destrier`, `r_short r_hunt r_long r_xbow r_horn r_eagle`, `t_tooth t_feather t_claw t_ring t_amulet t_sigil`.

### Ekonomi ve yapılar

| Tablo | Örnek | Not |
| --- | --- | --- |
| `goods` | `"amber": {"price": 70}`, yiyecekse `"food": true` | Ad: `G_AMBER`. Oyunun malları: `grain meat fish salt wood iron cloth spice silk` |
| `biome_goods` | `"forest": ["wood", "amber", "meat"]` | Her araziden çıkan 3 mal |
| `workshops` | `"amberworks": {"cost": 2000, "input": "amber", "units": 3, "out": 60, "upkeep": 12}` | Kurulum, girdi malı, günlük birim, gelir, gider |
| `fief_buildings` | `"walls": {"cost": 900, "days": 12}` | `cost`, `days`, `types`. Ad `BLDG_<ID>`, açıklama `BLDG_D_<ID>` |
| `buildings` | `"village": ["B_MILL", "B_WELL"]` | Yerleşim ekranında görünen bina adları |
| `lord_gear` | `"armor": ["a_coat", "a_mail", "a_scale", "a_royal"]` | Lord seviyesine göre 4 adım |
| `skills` | `"cry": {"cd": 15.0}` | Var olan yetenekleri ayarlamak için |

Tımar yapılarında sadece `mill`, `barracks` ve `walls` özel bir etki yapar. Yeni bir yapı inşa edilir ve görünür ama ek etkisi olmaz. Yeni yetenek eklemek de etkisiz kalır.

## Deniz: limanlar, gemiler, korsanlar (oyun 2.5+)

Haritada birbirine değmeyen krallıklara (ada, başka kıta) gemiyle gidilir. Oyuncu limandan gemi alır;
yürüyerek gidemeyeceği bir yere dokununca gemisi en yakın kıyıya gelir, onu karşıya taşır. Gemiler her açık
suda yol alır. Limanları, deniz yollarını ve korsan sayısını `world` içindeki `sea` ile ayarlarsın:

```json
"world": {
  "seed": 298,
  "sea": {
    "ports": ["King's Landing", "Pentos", "Volantis"],
    "auto_ports": false,
    "pirates": 10,
    "lanes": [["King's Landing", "Pentos"], ["Sunspear", "Volantis"]]
  }
}
```

| Alan | Anlamı |
| --- | --- |
| `ports` | Limanı olan yerleşimlerin adları (köy de olabilir). İskele en yakın denize, gerekirse birkaç yüz adım öteye konur. |
| `auto_ports` | `true` (varsayılan): kıyıdaki her şehir ve kale de liman olur. `false`: yalnızca `ports` listesi. |
| `pirates` | Denizlerde dolaşan korsan gemisi sayısı (varsayılan 8). Sadece denizdeki oyuncuya saldırırlar. |
| `lanes` | Liman çiftleri. Aralarındaki gemi yolu haritada deniz yolu olarak çizilir, korsanlar bu yollarda pusu kurar. |

Satılan gemiler `ships` tablosundadır: `price` (fiyat), `speed` (hız), `cap` (kahraman dahil kaç kişi taşır),
`comfort` (denizde moral kaybını çarpar, düşük olan iyidir). Ad `SHIP_<ID>`, açıklama `SHIP_D_<ID>`.

```json
"tables": {"ships": {"dromon": {"inherit": "carrack", "price": 5200, "speed": 9.5, "cap": 180}}},
"strings": {"SHIP_DROMON": {"en": "Dromon", "tr": "Dromon"}, "SHIP_D_DROMON": {"en": "A war galley.", "tr": "Bir savaş kadırgası."}}
```

## Hikâye görevleri (`quests`)

Her satır bir adımdır. `after` ile adımlar zincir olur. Bir adım koşulları sağlandığı ilk gün kendiliğinden başlar, `text` yazısını haber kartı olarak gösterir; bitince `done` yazısı çıkar ve ödül verilir.

```json
"quests": {
  "sd1": {"title": "SQ_SD1", "text": "SQ_SD1_T", "done": "SQ_SD1_D",
          "goal": "visit", "place": "Sisli Kale", "day": 1,
          "reward": {"gold": 150, "xp": 60}},
  "sd2": {"title": "SQ_SD2", "text": "SQ_SD2_T", "done": "SQ_SD2_D",
          "after": ["sd1"], "goal": "talk", "lord": "Kraliçe Ayla",
          "reward": {"renown": 5}},
  "sd3": {"title": "SQ_SD3", "text": "SQ_SD3_T", "done": "SQ_SD3_D",
          "after": ["sd2"], "goal": "defeat", "lord": "Kara Tolun", "days": 60,
          "reward": {"gold": 1000, "item": "w_yildizkilic", "troops": {"sisdiyar_arch2": 4}}}
}
```

| `goal` | Ne zaman biter | Gereken alanlar |
| --- | --- | --- |
| `visit` | Kahraman o yerleşime girince | `place` |
| `deliver` | Yerleşime `n` tane `good` ile girince (teslim edilir) | `place`, `good`, `n` |
| `gold` | Yerleşime en az `n` altınla girince (ödenir) | `place`, `n` |
| `win` | `n` savaş kazanılınca; `kind`: `bandit`, `lord`, `caravan` | `n`, isteğe bağlı `kind` |
| `talk` | Kahraman o lordla konuşunca (2.4+) | `lord` |
| `defeat` | O lordun ordusu savaşta yenilince (2.4+) | `lord` |
| `level` | Kahraman `n`. seviyeye gelince | `n` |
| `renown` | Ün `n` olunca | `n` |
| `none` | Hemen; sadece hikâye anlatan bir ara adım | |

| Alan | Anlamı |
| --- | --- |
| `title`, `text`, `done` | Başlık, başlarken ve bitince çıkan yazı. `strings` anahtarı ya da düz yazı. `title` zorunlu. |
| `after` | Önce bitmesi gereken adımlar: `["sd1"]` |
| `day`, `level` | En erken gün, en düşük kahraman seviyesi |
| `culture` | Sadece bu krallıktan başlayan oyuncular için. Boş = herkes |
| `place`, `lord` | Yerleşim ya da lord adı, listede yazdığın gibi, harfi harfine |
| `good` | Mal kimliği: `iron`, `grain` ya da kendi eklediğin |
| `days` | Süre; dolarsa adım başarısız olur ve hikâye orada biter. 0 = süresiz |
| `reward` | `gold`, `xp`, `renown`, `honor`, `item` (eşya kimliği), `troops` (`{"sisdiyar_arch2": 4}`) |

Aynı `after` ile iki adım yazarsan hikâye dallanır. Oyun yanlış bir yer ya da lord adını söylemez, adım sadece hiç bitmez; adları listeden kopyala-yapıştır yap.

## Metinler (`strings`)

```json
"strings": {
  "CULT_SISDIYAR": {"en": "Mistfolk", "tr": "Sis Halkı"},
  "IT_W_YILDIZKILIC": "Yıldız Kılıcı"
}
```

| Ne için | Anahtar |
| --- | --- |
| Krallığın halkı, açıklaması, adı | `CULT_<KRALLIK>`, `CULT_<KRALLIK>_DESC`, `KING_<KRALLIK>` |
| 6 asker adı | `T_<KRALLIK>_INF1 _INF2 _ARCH1 _ARCH2 _CAV1 _CAV2` |
| Eşya | `IT_<EŞYA>` (örn. `IT_W_YILDIZKILIC`) |
| Ticaret malı | `G_<MAL>` |
| Tımar yapısı | `BLDG_<YAPI>`, `BLDG_D_<YAPI>` |
| Görev yazıları | serbest; düzen için `SQ_...` |

Anahtar, kimliğin büyük harfli hali: `sisdiyar` → `SISDIYAR`. Anahtarda Türkçe harf olmaz. Yer ve lord adları anahtar değil, düz yazıdır. Unutulan bir anahtar oyunda olduğu gibi (`T_SISDIYAR_INF1`) görünür.

## Görseller

Hepsi **PNG**, **arka planı şeffaf**. Resmi olmayan her şey için oyun kendi çizimini kullanır.

| Ne | Dosya yolu | Boyut |
| --- | --- | --- |
| Eşya ikonu | `art/items/<eşya kimliği>.png` | 256 × 256 |
| Krallık seçimindeki asker portresi | `art/asker-<krallık>.png` | 217 × 384 |
| Haritadaki yerleşim | `art/yer-<çatı>-<city/castle/village>.png` | 320 × 272 |

Yerleşim resmi çatı tipine göre seçilir: `deco` içinde `backflag` → `pagoda`; `helm` içinde `onion` → `onion`; `deco` içinde `robe` ya da `jewelry` → `dome`; diğerleri → `cone`.

Oyun 4.0 ve sonrasında bir yerleşim resmini krallığın biyomuna göre de verebilirsin: `art/yer-<çatı>-<tür>-<biyom>.png` (örneğin karlı krallıkların kalesi için `art/yer-cone-castle-snow.png`). Varsa önce o kullanılır, yoksa biyomsuz resim.

## Modu telefona yükleme

Oyun modu internetteki bir bağlantıdan indirir; telefondaki bir dosyadan doğrudan yükleme yok.

1. Dosyayı doğrudan indirilebilen bir yere koy: tek `mod.json` için [GitHub Gist](https://gist.github.com) (**Raw** bağlantısı), zip için bir GitHub deposu (**Raw**) ya da Dropbox (`dl=1`). Google Drive genelde çalışmaz. Zip bağlantısı `.zip` ile bitmeli.
2. Oyunda **Modlar** → **Yüklü modlar** → en alttaki **Bağlantıdan yükle** kutusuna adresi yapıştır → **Yükle**.
3. Modu **Açık** yap ve **yeni oyun** başlat. Kayıtlı bir oyun hep başladığı modlarla açılır.

Modu güncellerken aynı bağlantıdan yeniden yükle; aynı `id` eskisinin üstüne yazar.

## Test etme

1. **JSON geçerli mi?** jsonlint.com'a yapıştır. Sık hatalar: fazladan ya da eksik virgül, kapanmamış `}` / `]`, akıllı tırnak (“ ”).
2. **Listede kırmızı yazı var mı?** "Yüklenemiyor: ..." nedenini de yazar: `JSON line 12`, `unknown table: item` (`items` olmalı), `id must be a lower-case identifier`.
3. **Yazılar doğru mu?** Ekranda anahtar görüyorsan `strings` içinde eksik.
4. **Harita doğru mu?** Her krallığın kendi bölgesinde şehri, kaleleri ve köyleri olmalı.
5. **Hikâye ilerliyor mu?** Bitmeyen adım çoğunlukla yanlış yazılmış bir yer ya da lord adıdır.

## Sık hatalar

| Belirti | Sebep | Çözüm |
| --- | --- | --- |
| "Olmadı: not a zip file" | Bağlantı bir web sayfası indiriyor | Doğrudan indirme bağlantısı kullan |
| "mod.json is missing in the zip" | Dosya adı farklı (`mod.json.txt`) | Adı tam olarak `mod.json` yap |
| Mod açık ama değişiklik yok | Eski kayıtlı oyun açıldı | Yeni oyun başlat |
| Krallıklar üst üste | İki krallığa aynı `grid` | Her krallığa ayrı `[x, y]` |
| Haritada yerler eksik | `places` listesi kısa | Her krallığa en az 7 ad |

Sadece kendi yaptığın ya da paylaşma hakkın olan içerik kullan: başka bir oyunun, kitabın ya da dizinin isimlerini, karakterlerini ve resimlerini kullanma.
