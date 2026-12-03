# Modunu Topluluk Modları listesine ekle

*English below.*

Oyunun **Topluluk Modları** ekranı bu repodaki [`catalog.json`](catalog.json) dosyasını okur. Buraya eklenen bir mod, birleştirildiği andan itibaren bütün oyuncuların listesinde görünür (oyunun 2.4 ve sonraki sürümleri).

## Adımlar

1. Modunu telefonda dene: **Bağlantıdan yükle** ile yükle, yeni oyun aç, hikâyesini oyna ([REHBER.md](REHBER.md)).
2. Bu repoyu **fork**'la (sağ üstteki *Fork* düğmesi).
3. Mod dosyanı `mods/` klasörüne koy:
   - resimsiz mod: `mods/<id>.json`
   - resimli mod: `mods/<id>.zip` (içinde `mod.json` ve `art/`)
   Dosya adı modun `id`'si olsun.
4. [`catalog.json`](catalog.json) içindeki `mods` listesinin sonuna bir giriş ekle (bir öncekinin `}`'inden sonra virgül koymayı unutma):

```json
{
 "id": "benim_modum",
 "name": {"en": "My Mod", "tr": "Benim Modum"},
 "author": "Adın",
 "version": "1.0",
 "tags": ["story", "items"],
 "description": {"en": "What it changes.", "tr": "Neyi değiştirdiği."},
 "url": "https://raw.githubusercontent.com/albayemre-maker/throneborn-mods/main/mods/benim_modum.zip"
}
```

5. **Pull request** aç. Otomatik kontrol (`Check mods`) JSON'u, kimliği ve bağlantıyı denetler; kırmızıysa nedenini yazar. Kendi bilgisayarında da çalıştırabilirsin: `python3 tools/check.py`.

## Kurallar

- `id` küçük harf, rakam ve `_`; listede başka bir modla aynı olmamalı. `catalog.json`'daki `id`, mod dosyasının içindeki `id` ile aynı olmalı.
- Modu güncellerken dosyayı değiştir ve `version`'ı hem modda hem listede artır. Oyuncular **Güncelle** düğmesini görür.
- Sadece kendi yaptığın ya da paylaşma hakkın olan içerik: başka oyunların, kitapların, dizilerin isimleri, karakterleri ve resimleri olmaz.
- Başkasının modunu değiştirme; ona öneri yaz.

---

# Adding your mod to the Community Mods list

The game's **Community Mods** screen reads [`catalog.json`](catalog.json) from this repository. Once your pull request is merged, your mod shows up for every player on game version 2.4 or newer.

1. Test your mod on a phone with **Install from a link** ([MODDING.md](MODDING.md)).
2. Fork this repository.
3. Put your mod in `mods/<id>.json` (no art) or `mods/<id>.zip` (`mod.json` plus `art/`).
4. Append an entry to `mods` in [`catalog.json`](catalog.json) (see the example above): `id`, `name`, `author`, `version`, `tags`, `description`, and `url` pointing at the raw file in this repository.
5. Open a pull request. The `Check mods` workflow validates the JSON, ids and links; run it locally with `python3 tools/check.py`.

Ids are lower-case letters, digits and `_`, unique, and must match the id inside the mod. Bump `version` in both places when you update a mod. Only share original content or content you have the right to share.
