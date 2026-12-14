<div align="center">

<img src="assets/profile-header.svg" width="100%" alt="Ael (0xAell) — Independent worlds, deterministic game systems, native and browser engines, and bilingual lyric films." />

<br />

[**Nullmere Online**](#nullmere-online) · [**Tervain**](#tervain) · [**Aeternum**](#aeternum) · [**Ashen Hallow**](#ashen-hallow) · [**Ante Motum**](#ante-motum) · [**Waypoint**](#waypoint) · [**Project Index**](PROJECTS.md)

[X: @0xAell](https://x.com/0xAell) · [YouTube](https://www.youtube.com/@0xAell) · [Farcaster: 0xael.eth](https://farcaster.xyz/0xael.eth) · [ael@dotmail.com](mailto:ael@dotmail.com) · [ael@mail.grokbot.com](mailto:ael@mail.grokbot.com)

</div>

---

I build independent games and worlds, high-utility tools for games I play, deterministic simulation engines across native Mac and browser runtimes, and bilingual lyric films that carry songs across languages. Everything below is public—either live today or being built in the open with playable prototypes and verified source.

---

## [Nullmere Online](https://github.com/0xAell/Nullmere)
*In active development · Native Apple silicon strategy MMO (`Swift` · `Metal` · `SpacetimeDB` · `Apple Intelligence`)*

<p align="center">
  <a href="https://github.com/0xAell/Nullmere/releases/tag/trailer">
    <img src="assets/nullmere/moonlit-lake.jpg" width="100%" alt="Nullmere Online: a full moon and stars reflected in a still black lake.">
  </a>
</p>

A persistent real-time multiplayer 4X strategy MMO built natively for Apple silicon Macs—written in **Swift** (`SwiftUI` and `AppKit`) with custom **Metal** renderers and an authoritative **SpacetimeDB** server realm. Everyone shares one continuous continent ringed around a dead black-glass lake and divided from the outer lake country by a six-pass ridge.

- **Persistent Realm & 28-Day Alliance Seasons:** Found a city beside fellow arrivals, raise multi-tier works on real-time timers, march armies across open ground to contest ridge passes, holy sites, and barrows of the Unquiet, and race rival alliances to raise a **Moonspire** first.
- **Grounded On-Device Commander Counsel:** Commanders advise the player locally through Apple's **Foundation Models** framework on Apple silicon, grounded directly on live realm state rather than scripted barks.
- **Synthesized & Recorded Night Soundscape:** Features original 3D models built solely for Nullmere alongside an adaptive score played live on recorded orchestral instruments and spatialized night, city, and battle audio written in code.

[**Watch the 1080p60 trailer**](https://github.com/0xAell/Nullmere/releases/tag/trailer) · [**nullmere.online**](https://nullmere.online) · [**Source & architecture**](https://github.com/0xAell/Nullmere)

---

## [Tervain](https://github.com/0xAell/Tervain)
*Playable `0.0.x` browser prototype suite · Open-world RPG & multi-model AI R&D case study (`TypeScript` · `C# WASM` · `Three.js` · `WebGL2` · `Unreal 5.9 Seed`)*

<table>
  <tr>
    <td width="50%" align="center">
      <a href="https://0xaell.github.io/Tervain/v0.0.3/">
        <img src="assets/tervain/westbank-golden-dusk.jpg" width="100%" alt="Tervain 0.0.3: Bellwether Vale 3D hex village and river crossing at golden dusk." />
      </a>
    </td>
    <td width="50%" align="center">
      <a href="https://0xaell.github.io/Tervain/v0.0.5/">
        <img src="assets/tervain/sundered-accord-chart.jpg" width="100%" alt="Tervain 0.0.5: Heightmap-engraved world chart of the six realms and packet-ship lanes." />
      </a>
    </td>
  </tr>
</table>

An open-ended **game-engineering case study and multi-model AI experimentation lab** exploring how classic European faction RPGs, strict tabletop tactics, hex homesteading, and custom-IP world compilation can converge into one modular foundation—tested in the open across six playable pre-alpha browser worlds before moving to `0.1.0`.

- **Six-Realm Voyages & Living First Towns:** Span from **The Sundered Accord (`0.0.5`)**—a continuous **32 × 24 km** world of six realms, 25 settlements, trainer-gated Learning Points, 12 factions, and nine clock-synchronized packet-ship and cliffside sky-barge routes—down to intimate living river villages where scheduled residents bake, trade from finite stock, queue cleanly at market berths, and file witness complaints.
- **Free-Flow Peace, Strict 5e Hex Combat & Homesteading:** Walk, wade shallows, gather, build caravan wagons or reed punts (**Rillbank Commons**), and resolve social checks in real time; enter fifth-edition SRD 5.1 initiative only on hostility (**1 movement point per traversable hex**) over a **C# / .NET WebAssembly** simulation and **Three.js** renderer (**The Witness Roads**), alongside a sea-turtle tidal fable (**The Wandering Isle `0.0.4`**) and the original **WebGL2 + Rapier** isometric valley (**Bellwether Vale `0.0.1`**).
- **Custom-IP Portability & Automated Play-Gates:** Decouples continents, settlement blueprints, ship timetables, chronicles, and rules into engine-agnostic JSON/TypeScript layers and a CI-verified **Unreal Engine 5.9 C++ DataTable port seed**, guarded by headless Playwright playthroughs and million-frame motion/lighting studies.

[**Play `0.0.5` Sundered Accord**](https://0xaell.github.io/Tervain/v0.0.5/) · [**Play `0.0.3` Witness Roads**](https://0xaell.github.io/Tervain/v0.0.3/) · [**Play Rillbank Commons**](https://0xaell.github.io/Tervain/v0.0.3/solo.html) · [**Play `0.0.1` Isometric Vale**](https://0xaell.github.io/Tervain/) · [**R&D Case Study**](https://github.com/0xAell/Tervain/blob/main/docs/production/case-study.md) · [**Source**](https://github.com/0xAell/Tervain)

---

## [Aeternum](https://github.com/0xAell/Aeternum)
*Live on CurseForge · Zero-dependency world map & encounter intelligence addon for World of Warcraft: Forever (`Pure Lua`)*

<p align="center">
  <a href="https://www.curseforge.com/wow/addons/aeternum">
    <img src="assets/aeternum/forever-boss-guide.jpg" width="100%" alt="Aeternum dungeon map in World of Warcraft: Forever showing Durgen Dirgehammer boss tactics, class and racial counters, and filtered usable loot." />
  </a>
</p>

A live, self-contained map addon for *World of Warcraft: Forever* built directly onto Blizzard's native world map, tooltips, and dressing room—shipping its entire verified database offline with **zero external library dependencies**.

- **Character-Aware Boss Tactics & Usable Loot:** Automatically detects your **class, race, weapon proficiencies, learned professions, and quest log** to tailor multi-floor dungeon maps, multi-phase boss mechanics, class/racial counters (such as *Tremor Totem* or *Stoneform*), filtered usable drops, and live equipped-stat comparisons.
- **Offline Trainer Catalogues, Party Callouts & Minimap Bearings:** Inspect trainer spells, recipes, ranks, and coin costs across Azeroth before travelling; coordinate priority counters in five-player groups via tank/leader-arbitrated encounter callouts; and follow persistent waypoint bearings to tricky multi-wing dungeon doors across `/reload`.

[**Install on CurseForge**](https://www.curseforge.com/wow/addons/aeternum) · [**Latest release**](https://github.com/0xAell/Aeternum/releases/latest) · [**Source & mechanics audit**](https://github.com/0xAell/Aeternum)

---

## [Ashen Hallow](https://github.com/0xAell/Ashen-Hallow)
*Live browser game & standalone offline release · Deterministic tactical fantasy autobattler (`TypeScript`)*

<table>
  <tr>
    <td width="50%" align="center">
      <a href="https://0xaell.github.io/Ashen-Hallow/">
        <img src="assets/ashen-hallow/title.jpg" width="100%" alt="Ashen Hallow title screen showing a crowned knight beneath a red eclipse." />
      </a>
    </td>
    <td width="50%" align="center">
      <a href="https://0xaell.github.io/Ashen-Hallow/#v1-ORC-veteran-413">
        <img src="assets/ashen-hallow/battle.jpg" width="100%" alt="Ashen Hallow tactical battle showing Human knights screening archers and mages against Orc flankers." />
      </a>
    </td>
  </tr>
</table>

A single-player tactical fantasy autobattler playable immediately in the browser or as a **self-contained single-file offline HTML build** bundling the engine, artwork, typography, and score with SHA-256 verification.

- **Persistent Warhosts & Economic Stakes:** Command asymmetric Human or Orc formations where surviving veterans carry promotions between rounds, structures keep their wounds, mines and high-interest war loans trade tempo against economy, permanent Oaths reshape the run, and an escalating late-campaign eclipse burns both hearts.
- **Frame-Verified Simulation & Shareable Seeds:** Backed by automated multi-hundred-campaign frame-by-frame balance checks and Chromium/WebKit Playwright suites, complete with rewindable post-battle strike/kill telemetry, a shared UTC **Daily Vigil**, and compact URL-hash challenge links.

[**Play in your browser**](https://0xaell.github.io/Ashen-Hallow/) · [**Try a seeded challenge**](https://0xaell.github.io/Ashen-Hallow/#v1-ORC-veteran-413) · [**Download v0.1.0 offline HTML**](https://github.com/0xAell/Ashen-Hallow/releases/tag/v0.1.0) · [**Source**](https://github.com/0xAell/Ashen-Hallow)

---

## [Ante Motum](https://github.com/0xAell/Ante-Motum)
*Packaged Roblox build · Time-coupled first-person shooter & deterministic 120 Hz replay cinema (`Pure Luau`)*

<table>
  <tr>
    <td width="50%" align="center">
      <a href="https://github.com/0xAell/Ante-Motum">
        <img src="assets/ante-motum/clock-in.jpg" width="100%" alt="Ante Motum Reception title view with a Crimson Sentinel at 17:59 in the Office of Hours." />
      </a>
    </td>
    <td width="50%" align="center">
      <a href="https://github.com/0xAell/Ante-Motum">
        <img src="assets/ante-motum/records-still.jpg" width="100%" alt="Frozen 120 Hz replay in Records showing a Crimson Sentinel shattering mid-air." />
      </a>
    </td>
  </tr>
</table>

*17:59 at the Office of Hours.* A time-coupled first-person roguelite built in **pure Luau** and compiled cleanly to `.rbxl` artifacts through an automated CI verification pipeline.

- **Per-Player Time Dilation, Shared Last Bus:** Stand still to freeze your department room, read incoming projectile lines, and graze shots to charge your next Pulse—while across the server players rescue eight night-shift clerks to light every window on the shared **18:02 bus**.
- **120 Hz Frozen Replay Cinema & Procedural Craft:** Features procedural `EditableMesh` weaponry, directional **Carbon** dual-shatter puzzles, free-camera replay scrubbing around suspended mid-air fragments, *Steady* and *Soft* accessibility modes, and an adaptive department-reactive musical score with captioned dual-voice dialogue.

[**Source, handbook & audio**](https://github.com/0xAell/Ante-Motum) · [**Automated `.rbxl` builds**](https://github.com/0xAell/Ante-Motum/actions/workflows/check.yml)

---

## [Waypoint](https://github.com/0xAell/Waypoint)
*Published catalog · Word-timed bilingual lyric films & bespoke motion visuals (`JavaScript` · `Motion & Typography`)*

<table>
  <tr>
    <td width="50%" align="center">
      <a href="https://www.youtube.com/watch?v=_qtK3dAkF6c">
        <img src="assets/waypoint/sun-will-be-born-folio.gif" width="100%" alt="Родится солнце (The Sun Will Be Born) — winged golden sun and musical pen trace drawn on warm rag paper." />
      </a>
    </td>
    <td width="50%" align="center">
      <a href="https://www.youtube.com/watch?v=QCS4topzxc8">
        <img src="assets/waypoint/little-sun-canyon.gif" width="100%" alt="Солнышко (Little Sun) — golden sunrise and corona ring reflected across dark canyon water." />
      </a>
    </td>
  </tr>
</table>

A curated collection of bilingual lyric videos on YouTube timed word by word to the original vocal performance, giving equal typographic weight and cadence to the song's own language and its meaning-linked translation.

- **Cross-Language Vocal Timing:** Primarily pairs Russian songs with English alongside editions in French, Spanish, Argentine Spanish, and Japanese—handling three-language layouts and keeping overlapping duet voices on distinct, speaker-colored lines.
- **Original Motion Pieces & Verified Attribution:** Couples recordings with custom procedural and illustrated visual films (burnished gold-ink folios, stitched topographic trail maps, canyon sunrises, stained-glass fractures, and pine growth-ring shaders), backed by a schema-generated public credits catalog.

[**Watch «Кэцхен» (Mountain Witches)**](https://www.youtube.com/watch?v=h-ahVVfUcnw) · [**Watch «Родится солнце» (The Sun Will Be Born)**](https://www.youtube.com/watch?v=_qtK3dAkF6c) · [**YouTube (@0xAell)**](https://www.youtube.com/@0xAell) · [**Full catalog & credits**](https://github.com/0xAell/Waypoint)

---

## Elsewhere & Archive

- **[Full Project Index (`PROJECTS.md`)](PROJECTS.md):** High-fantasy writing and worldbuilding ([Neodym](https://github.com/0xAell/Neodym)), downloadable Hyperliquid market charts and historical references ([Silver Terminal](https://0xaell.github.io/Silver-terminal/) · [Silver](https://github.com/0xAell/Silver)), SpacetimeDB research, and earlier Farcaster clients and game prototypes.
- **[Warpkeep](https://github.com/0xAell/Warpkeep):** Nullmere's predecessor. Development has halted, and its Apache-2.0 source and CC0 visual asset archive remain public.

---

<div align="center">

**Contact & Channels**

[X: @0xAell](https://x.com/0xAell) · [YouTube: @0xAell](https://www.youtube.com/@0xAell) · [Farcaster: 0xael.eth](https://farcaster.xyz/0xael.eth) · [ael@dotmail.com](mailto:ael@dotmail.com) · [ael@mail.grokbot.com](mailto:ael@mail.grokbot.com)

</div>
