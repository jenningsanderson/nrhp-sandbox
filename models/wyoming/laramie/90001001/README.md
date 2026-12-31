---
nrhp_ref: '90001001'
name: Beatty, Charles L., House
state: wyoming
county: Laramie
city: Cheyenne
address: 2320 Capitol Ave.
gers_id: 274f1a88-1dd6-44f9-8d8c-a3d1627a21da
status: finished
held_reason: null
footprint_problem: one-of-several
footprint_evidence: 'two footprints modelled together: house 274f1a88-1dd6-44f9-8d8c-a3d1627a21da
  v2 named ''Charles L. Beatty House'' (score 31.7, dist 25.4 m, 213.0 m2, height
  7.65 m, name-sim 0.68) and garage d4dfc894-6bac-40ca-8d20-049e3b564f66 v2 (score
  19.3, dist 20.7 m, 93.1 m2, approx 14.1x7.0 m) southwest of the house as documented;
  anchor is the mean of all ring vertices of both footprints'
lon: -104.8201221
lat: 41.1394899
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001001.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001001.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001001
sculpt: sculpt.py
anchor:
  lon: -104.8201221
  lat: 41.1394899
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 01030000000100000009000000a2a1da3b7e345ac000bdba74dd914440f013ac167d345ac0d89134c9d99144401421753b7b345ac0c6f2f807db914440af8916ea7a345ac08a22ff27da9144404a68812c7a345ac0a21c16b4da914440af2a56687b345ac088b43286de914440fc96efcf7b345ac0f498373dde9144407f750b137c345ac08e716a0cdf914440a2a1da3b7e345ac000bdba74dd914440
  bbox:
  - -104.8203389
  - 41.139341
  - -104.8199569
  - 41.1396194
publishable: true
gers_ids:
- 274f1a88-1dd6-44f9-8d8c-a3d1627a21da
- d4dfc894-6bac-40ca-8d20-049e3b564f66
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001001 - Beatty, Charles L., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31 (paced, sequential); Section 7 read, photos viewed. Modified American Foursquare (c.1916, Kendrick Building): two-story red brick, low-pitched hipped roof with exaggerated boxed eaves/modillions, single hipped dormer centred on the NE facade, stone belt course below second-story windows, asymmetrical double-hung sash (mostly 12/1 above, 10/1 below), enclosed NE front porch with eight tall 15-light windows and squared columns, porch roof wrapping SE to a porte-cochere on buttressed brick half-walls, canted SE bay with hipped hood, small enclosed SW porch with deck, two chimneys. Contributing garage SW of the house in the same style: red brick, hipped roof, north door with flanking windows, east vehicle-door opening, chimney.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[90001001]: house 274f1a88-1dd6-44f9-8d8c-a3d1627a21da v2 named 'Charles L. Beatty House' (score 31.7, dist 25.4 m, 213.0 m2, height 7.65 m) and garage d4dfc894-6bac-40ca-8d20-049e3b564f66 v2 (93.1 m2, approx 14.1x7.0 m) southwest of the house, modelled together; anchor is the mean of all ring vertices of both footprints. footprintProblem: `one-of-several`. Anchor unverified. The nearer large Hathaway State Office Building candidate was rejected on name/size/position.

## Stages

1 Massing: foursquare block and hipped roof, enclosed porch, porte-cochere roof, SE bay, SW porch, chimneys, garage and hipped roof. 2 Openings: porch window band/doors/steps, upper and side windows on all elevations, bay and basement windows, garage door/windows/vehicle opening. 3 Materials: stone belt course, eave bands, dormer, porch columns and low wall, porte-cochere half-walls/posts, deck rail, garage eave/base bands.

## Palette / heights

Red brick, black asphalt-shingle roofs; house eave 7.0 m (Overture height 7.65 m), ridge 9.8 m, chimneys 10.6 m, garage ridge 5.4 m, estimated from photos; pending judge.

## Gaps / unmodelled complex members

Both contributing buildings modelled (not partial); cinder-block wall, landscaping and interior not modelled. No Mapillary needed; NPS photos sufficient.

## Stage 5 fix (2026-12-31, pending independent re-judge)

Addressing the stage-3 judge verdict (HELD, mean 3.4; largest discrepancy
the dormer), `sculpt.py` edited by hand only — embedded
`FOOTPRINTS`/anchor/WKB unchanged, `JUDGE.md` and the county index
untouched, judged `rounds/stage-1..3.gltf` preserved byte-for-byte (the
script now builds only the stage-5 candidate):

- **Hipped dormer**: gabled dormer replaced by a hipped dormer centred
  on the NE facade — brown wood-shingle sides, boxed eave with
  modillions matching the main roof, front breaking the main eave,
  band of three distinct nine-light windows.
- **Porte-cochere**: flat slab replaced by a hipped roof continuous
  with the porch roof over continuous buttressed brick half-walls
  (south + east) with squared posts.
- **Canted SE bay**: rectangular projection replaced by a genuinely
  canted bay (angled cheeks) with narrow hipped hood; front window
  flanked by cheek windows (8/1-by-12/1 arrangement abstracted).
- **Modillions**: blocks added under main, porch, dormer and garage
  eaves. Rendered from the east/northeast (az 0) so house and garage
  are both in frame, per the judge.

`candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256
`9bd4066a85d5dccc5b9ea48c50667666e120e9c451476d77e52a4df4f0599939`,
3,994 triangles); rerunning `sculpt.py` clean (candidate deleted first)
reproduces it. `render.png` (render_fit az 0 el 16) plus NE/SE checks
were viewed against the nomination photos: hipped dormer with three
windows, porte-cochere hip on half-walls, canted bay and modillions
all read as photographed. Status remains held pending independent
re-judge; front-matter heights above are the stage-3 values for the
coordinator to update.

## Judge reviews

# Judge review — 90001001 Beatty, Charles L., House

Independent stage-3 judge (not the sculptor), 2026-12-31. Render and
`sculpt.py` compared against nomination Section 7 (Kendrick Building
continuation sheets) and photos in the shared Wyoming NPS cache
(no new NPS fetch; no Overpass).

- Identity: 2320 Capitol Ave., Cheyenne, Laramie County, Wyoming —
  modified American Foursquare house (c.1916) with contributing
  garage to the west/southwest.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001001.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001001.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/90001001
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `21497cf49ba73feb4fa46f4b09badd3d286be827e98bdae7fab57d4ec460d017`).
- footprintProblem: `one-of-several`. Both modelled footprints
  verified in `FOOTPRINTS` and in the geometry: house
  `274f1a88-1dd6-44f9-8d8c-a3d1627a21da` v2, named "Charles L.
  Beatty House" (main block, enclosed porch, porte-cochere and bay
  modelled within it), and garage
  `d4dfc894-6bac-40ca-8d20-049e3b564f66` v2 (model 14.1 × 7.0 m)
  southwest of the house as documented. Anchor is the mean of all
  ring vertices of both footprints and remains unverified; the
  nearer Hathaway State Office Building candidate was correctly
  rejected in the README.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.4** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint
fit ≥ 3. This fails on mean alone, narrowly. Ship-everything
applies regardless: it ships with quality noted, and iteration
continues.

## Reasoning

The house is immediately recognisable: two-story red-brick
foursquare under a low-pitched hipped roof with exaggerated eaves,
stone belt course below the second-story windows, enclosed front
porch with its band of eight tall windows, squared columns, door
and steps, asymmetrical sash on all elevations, two house chimneys,
and the matching hipped-roof brick garage with the documented
opening counts (north door flanked by two tall and two shorter
windows, three south, one west, east vehicle-door opening) and its
own chimney. Window regularity is preserved; no complexity was
added without evidence.

**Largest discrepancy:** the single dormer centred on the front
facade is a triangular gabled dormer with a low dark window strip,
where Section 7 and the photos show a hipped dormer — exaggerated
eaves and modillions matching the main roof, brown wood-shingle
sides, and a band of three nine-light windows. Close behind: the
porte-cochere is a flat slab on slender posts over small brick
piers, reading as a carport, instead of the porch's hipped roof
wrapping to the southeast on buttressed brick half-walls with
squared post columns; and the southeast canted bay is a shallow
rectangular projection, not a canted bay with a hipped hood.
Modillions are only an eave band.

**Stage-5 fixes (in priority order):**
1. Rebuild the dormer as documented: hipped roof with wide eaves,
   shingle-clad sides, three distinct nine-light windows.
2. Give the porte-cochere a hipped roof continuous with the porch
   roof and continuous buttressed brick half-walls under the posts.
3. Make the southeast bay genuinely canted with its narrow hipped
   hood and 8/1-flanked-by-12/1 window arrangement.
4. Add modillion blocks under the main, porch and garage eaves;
   re-render from the northeast so house and garage are both judged
   in frame (the garage walls are hidden behind the house roof in
   the current render).

---

## Independent stage-5 re-judge — 2026-12-31

Independent re-judge (did not sculpt or fix this model). Render,
README and `sculpt.py` compared against nomination Section 7 and
photos in the shared Wyoming NPS cache (no new NPS fetch).
Candidate identity verified: `candidate.gltf` is byte-identical to
`rounds/stage-5.gltf` (sha256
`9bd4066a85d5dccc5b9ea48c50667666e120e9c451476d77e52a4df4f0599939`).
footprintProblem: `one-of-several` (house + garage both modelled;
anchor unverified — unchanged).

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.5** |

Verdict: **PASS** (publishable) — meets mean ≥ 3.5, no category
< 3, footprint fit ≥ 3, narrowly.

All four stage-3 fixes read in the render, with house and garage
both in frame: hipped dormer centred on the front facade with a
band of three windows, porte-cochere/porch hipped roof on
buttressed brick half-walls with squared posts, modillion blocks
under the eaves, and the canted bay in the script; foursquare
massing, enclosed porch window band, stone belt course, two
chimneys and the hipped-roof garage remain recognisable and
regular, with no complexity added without evidence.

**Largest regression / discrepancy:** none material — the garage
vehicle opening reads as a pale blank slab rather than a dark
opening, and dormer/porch lights are small and over-regular at
this distance; neither drops a category below the bar.
