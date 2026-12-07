# Making Throneborn mods

A mod is one JSON file, `mod.json`. It changes the game's content tables (the files in `data/`):
the map and its realms, places, lords, troops, items, buildings, goods and story quests.
Players install mods in **Mods** on the title screen: from **Community Mods**, from a link to a
`.json` or `.zip` file, or by copying files into the mod folder shown on that screen.
Switched-on mods change the next new game. A saved game always loads with the mods it was started with.

Two complete examples ship with the game: [`mods/elderwood.json`](mods/elderwood.json) (high fantasy)
and [`mods/ashen_crowns.json`](mods/ashen_crowns.json) (grim feudal). Copy one and change it.

## The file

```json
{
  "id": "my_mod",
  "name": {"en": "My Mod", "tr": "Benim Modum"},
  "author": "you",
  "version": "1.0",
  "format": 1,
  "description": {"en": "What it changes.", "tr": "Neyi değiştirdiği."},
  "world": {"seed": 1234},
  "replace": ["cultures", "places", "lord_names", "soldier_names"],
  "tables": { "items": { ... }, "cultures": { ... } },
  "strings": { "IT_W_MYSWORD": {"en": "My sword", "tr": "Kılıcım"} }
}
```

| Field | Meaning |
| --- | --- |
| `id` | Lower-case letters, digits and `_`. Must be unique; installing a mod with the same id replaces it. |
| `name`, `description` | Plain text or `{"en": ..., "tr": ...}`. |
| `world.seed` | Optional. Every new game uses this map shape instead of a random one. |
| `world.layout` | Optional, game 3.9+. Pins places inside their realm: `{"Winterfell": [0.45, 0.42], ...}`, x and y as fractions (0-1) of the realm's map region (its `grid` cell). Unpinned places are scattered as before; a pin in the sea is moved onto land. Best with a fixed `world.seed`. |
| `world.sea` | Optional. Harbours, sea lanes and pirates, see [The sea](#the-sea). |
| `replace` | Tables emptied before your rows are added (a total conversion). Leave a table out to add to or change the base game's rows instead. |
| `tables` | Table name → rows by id. See below. |
| `strings` | Every text the game shows for your new ids (realm names, troop names, item names, quest texts). |

### Rows

* A new id adds a row (new ids are added at the end, so menus and loot keep their order).
* An existing id changes only the fields you give. Sub-objects such as `look` or `mods` are merged.
* `null` removes a row: `"w_katana": null`. A field set to `null` is removed from the row.
* `"inherit": "<id>"` starts the row from a copy of another row (also from a base row of a table you replaced).
  `"w_starblade": {"inherit": "w_master", "price": 2600, "crit": 9}`
* Colours are `"#rrggbb"`, map cells are `[x, y]`.

## Tables

| Table | Ids | What a row holds |
| --- | --- | --- |
| `cultures` | realm id | The realm: `grid` cell `[x, y]` on the 4×4 map (0-3, one realm per cell), `biome` (snow, forest, grass, olive, steppe, east, arid, desert, jungle), colours `color color2 trim skin beards`, kit `helm` (3 helmets), `w` (5 weapons: inf1, inf2, archers, cav1, cav2), `armor2`, `shield`, `cav2` (cav, harch, camel, elephant), optional `style2` (great, dual), `deco`, `cav1_ranged`, and `mods` stat bonuses (`inf_hp inf_atk inf_armor arch_dmg arch_rng cav_hp cav_atk cav_armor cav_speed speed`). Optional `types`: the realm's settlements, first one must be `"city"` (default city, 2 castles, 4 villages). Easiest: `"inherit"` a base culture and change what differs. |
| `places` | realm id | Settlement names in the order of `types` (city first). |
| `lord_names` | realm id | Lord names; the first is the ruler. |
| `soldier_names` | realm id (+ `bandit`) | Names for soldiers in your army. |
| `troop_slots` | inf1 inf2 arch1 arch2 cav1 cav2 | Base stats of each step of every realm's troop tree. |
| `troops` | `<realm>_<slot>` | Changes to one realm's troop: any stat, `look` (merged), `up` (what it upgrades to, `""` for none). |
| `bandit_troops`, `bandit_look` | | Outlaws. |
| `items` | item id | `slot` (weapon shield armor helmet horse ranged trinket), `price`, stats `atk armor hp crit dodge ranged`, `spd` (attack time), `speed` (map), `two`, `q` quality 1-4, looks `look coat barding cape`. Name: `IT_<ID>` in `strings`. Art: `art/items/<id>.png` in a folder or zip mod. |
| `goods`, `biome_goods` | | Trade goods (`price`, `food`) and what each biome produces. Name: `G_<ID>`. |
| `buildings` | village castle city | The buildings listed in each settlement type. |
| `fief_buildings` | building id | What you can build in your own fiefs: `cost`, `days`, `types`. Name `BLDG_<ID>`, description `BLDG_D_<ID>`. |
| `workshops` | workshop id | City workshops: `cost input units out upkeep`. |
| `lord_gear` | | Lords' gear by quality step. |
| `skills` | skill id | Hero skill tree. |
| `quests` | step id | Story quests, see below. |
| `ships` | ship id | Ships sold in harbours: `price`, `speed`, `cap`, `comfort`. See [The sea](#the-sea). |

Texts a new realm needs: `CULT_<ID>`, `CULT_<ID>_DESC`, `KING_<ID>` and the six troop names
`T_<ID>_INF1`, `T_<ID>_INF2`, `T_<ID>_ARCH1`, `T_<ID>_ARCH2`, `T_<ID>_CAV1`, `T_<ID>_CAV2`.

## The sea

Realms that do not touch on the map (an island, another continent) are reached by ship. Players buy a
ship in a harbour, and when they tap a place they cannot walk to, the ship comes to the nearest coast
and carries them over. Ships sail over any open water; harbours, lanes and pirates can be set in `world`:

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

| Field | Meaning |
| --- | --- |
| `ports` | Settlement names (or ids) that have a harbour, villages too. The harbour's dock is put on the nearest sea, even a few hundred paces away. |
| `auto_ports` | `true` (default): every coastal city and castle also gets a harbour. `false`: only the `ports` list. |
| `pirates` | How many pirate crews roam the seas (default 8). They only attack parties at sea. |
| `lanes` | Pairs of harbours. The ship route between them is drawn on the map as a sea lane, and pirates like to lurk along it. |

The ships for sale are the `ships` table: `price`, map `speed`, `cap` (men aboard, hero included) and
`comfort` (multiplies the morale lost at sea; lower is better). Names `SHIP_<ID>`, descriptions `SHIP_D_<ID>`.

```json
"tables": {"ships": {"dromon": {"inherit": "carrack", "price": 5200, "speed": 9.5, "cap": 180}}},
"strings": {"SHIP_DROMON": {"en": "Dromon", "tr": "Dromon"}, "SHIP_D_DROMON": {"en": "A war galley.", "tr": "Bir savaş kadırgası."}}
```

## Story quests

Each row of `quests` is one step. Steps chain with `after`, which is how you write a storyline.
A step starts by itself on the first day its conditions are met, and shows its `text` as a news card.

```json
"ec3": {
  "title": "SQ_EC3", "text": "SQ_EC3_T", "done": "SQ_EC3_D",
  "after": ["ec2"], "day": 0, "level": 0, "culture": "",
  "goal": "deliver", "good": "iron", "n": 10, "place": "Khar Durn", "days": 40,
  "reward": {"gold": 0, "xp": 0, "renown": 10, "honor": 0, "item": "w_runeaxe", "troops": {"durnhold_inf2": 3}}
}
```

| Goal | Done when |
| --- | --- |
| `visit` | the hero enters `place` (a settlement name) |
| `deliver` | the hero enters `place` carrying `n` of `good` (they are handed over) |
| `gold` | the hero enters `place` with `n` gold (it is paid) |
| `win` | `n` battles are won; `kind` limits them to `bandit`, `lord` or `caravan` |
| `talk` | the hero talks to `lord` (a lord name from `lord_names`) |
| `defeat` | the hero wins a battle against `lord`'s army |
| `level`, `renown` | the hero reaches `n` |
| `none` | at once (a story beat that only shows its text) |

`days` is the time allowed (0 = no limit); a step that runs out fails and its storyline stops there.
`culture` limits a step to heroes of one realm.

## Folder and zip mods

To ship painted art, make a folder with `mod.json` and an `art/` folder laid out like the game's
`art/` (for example `art/items/w_starblade.png`, `art/asker-sylvaran.png`), and zip it.
Map icons are `art/yer-<roof>-<city|castle|village>.png`; from game 3.9 a biome variant
`art/yer-<roof>-<type>-<biome>.png` (for example `yer-cone-castle-snow.png`) is used first for realms of that biome.
Missing pictures fall back to the drawn art.

## Community Mods list

The Community Mods screen reads an online index (`Mods.CATALOG_URL`: `catalog.json` in the public
[throneborn-mods](https://github.com/albayemre-maker/throneborn-mods) repository, same shape as
[`catalog.json`](catalog.json)) and falls back to the list shipped with the game, so new
mods show up without a game update. Players list a mod by opening a pull request there that adds an
entry with `id`, `name`, `author`, `version`, `tags`, `description` and the `url` of its `.json` or `.zip`.
Entries that also have a `file` in the shipped list install from the game's own copy when offline.

Only publish mods you have the right to share: original content, or content whose license allows it.
