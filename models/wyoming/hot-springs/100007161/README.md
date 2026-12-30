---
nrhp_ref: '100007161'
name: Malta Lodge No. 17 AF&AM
state: wyoming
county: Hot Springs
city: Thermopolis
address: 521 Arapahoe St.
gers_id: e32315bf-33bc-4874-8a9f-d91ffe26b953
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; detail provisional: nomination not digitized, substitute photo;
  stepped footprint annex unverified'
lon: -108.21090534
lat: 43.64702628
eave_height_m: 8.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007161.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007161.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007161
  substitute_photo: https://maltalodge17.org/wp-content/uploads/2026/03/dirtst.jpg
  substitute_history: https://historicwyoming.org/profiles/malta-lodge-17-history/
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; detail provisional: nomination not digitized, substitute
    photo; stepped footprint annex unverified'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.21090534
  lat: 43.64702628
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000090000006d1e87c17c0d5bc09fcdaacfd5d245402e7bc84a820d5bc081b4ff01d6d245407c8b3d6a820d5bc001da56b3ced245401e75cf15800d5bc079245e9eced245401859d70d800d5bc0123f106ad0d245409b2622b27e0d5bc05a057b5dd0d24540606a95aa7e0d5bc07da7131ad2d2454043b6e2d17c0d5bc0dcaf4c09d2d245406d1e87c17c0d5bc09fcdaacfd5d24540
  bbox:
  - -108.2110849
  - 43.6469305
  - -108.2107395
  - 43.647156
publishable: false
---

# 100007161 - Malta Lodge No. 17 AF&AM

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the historic
photograph. No generic generator, no photo textures. Index/county README
are the coordinator's; not touched here. Status: **PENDING-JUDGE**.
Nomination Text+Photos PDFs are **not digitized** (NPS pdfhost returns a
placeholder PNG; cached as such). Substitute historic photo/history used
(see front matter); Mapillary searched, no panoramas within 300 m.

## Evidence (nomination not digitized; substitute photo viewed)

- Historic Masonic Temple photograph (Malta Lodge #17 / Alliance for
  Historic Wyoming): two-story brick block, ground-floor storefront with
  two large display windows, central door with transom, side lodge door;
  upper paired arched windows flanking a pale stone Masonic cross
  lettered MASONIC / 1906; panelled brick parapet, stone quoins, plain
  side wall, small rear chimney. Lodge history: cornerstone laid 1905,
  occupied that fall; local press: built 1905, facade-improvement grants
  sought 2020-21. Listed 2021-11-22.

## Match decision

Top candidate `e32315bf` accepted: score 90, NRHP point inside footprint,
526.5 m2. **Footprint-fit evidence for coordinator (footprintProblem):
the footprint is stepped - an 11.4 m-wide west block with the full
24.9 m depth (the lodge, matching the photo frontage) plus middle/east
parts stepping back north in two stages. Those eastern parts are
modelled as a 4.2 m annex; they may be an addition or a merged
neighbour, unverified without the nomination.** Anchor unverified.

## Stages

1. Massing: two-story west lodge block + stepped lower east annex, flat
   roofs behind parapets, rear chimney.
2. Openings/features: two display windows, central door + transom, lodge
   side door, paired arched upper windows, pale Masonic cross, side/rear
   and annex openings.
3. Materials/refinement: panelled parapet, stone quoins, storefront
   cornice band, plinth, annex coping; red-brick texture. Candidate =
   stage 3, PENDING-JUDGE.

## Palette / heights

Red brick, pale stone trim/cross, dark storefront glass, dark flat roofs.
Lodge parapet 8.4 m, chimney 9.4 m (historic-photo proportion; Overture
height 6.21 m); annex 4.2 m (assumed).

## Gaps

- No digitized nomination: current facade condition, annex identity/
  height, side/rear openings and exact heights are unverified; model
  follows the historic photo for the front.
- Cross lettering (MASONIC/1906) not modelled as text.

## Stage 5 fix round (2026-12-30, pending-rejudge)

Judge (stage 3, provisional -- nomination not digitized): mean 2.4
HELD; largest discrepancy the identifying front facade (cross
speckles, invisible parapet, asymmetric storefront), unverified
annex dominating, panelization bowties.
Fixes: front rebuilt at corrected proportion -- legible raised pale
Masonic cross (0.62 m upright, 1.7 m arm, proud of wall) centred
between smaller paired arches (2.1 -> 1.55 m wide, symmetric);
storefront displays shrunk (3.1 -> 2.4 m) and symmetric about the
central door/transom, side lodge door kept; panelled parapet proud
of a recessed flat roof with stone coping; stone quoins as legible
blocks; fine panelization (2.4 -> 0.7 m) for continuous brick and
regular openings. Annex downgraded: lowered 4.2 -> 3.7 m, plain,
all invented annex openings removed, still flagged provisional;
invented west-wall windows removed (plain side wall in historic
photo). Regression/detail check: no new invented detail.
Skipped: annex identity/height/material and parapet height
(8.4 m vs Overture 6.21 m) verification (judge fixes 3-4) -- no
digitized nomination or current imagery in cache; cross lettering
MASONIC/1906 not modelled as text. All detail remains provisional.
Candidate = `rounds/stage-5.gltf`, status **PENDING-REJUDGE**.

## Judge reviews

# Judge — 100007161 Malta Lodge No. 17 AF&AM (Hot Springs)

Independent judge (not the sculptor), 2026-12-30. Evidence: nomination
not digitized — judged from substitute evidence in README/sculpt.py
(historic Masonic Temple photograph description, lodge history),
render.png, rounds/stage-1–3.gltf presence. All detail scores are
PROVISIONAL pending the digitized nomination/current photos. Pass bar:
mean ≥3.5, no category <3, Footprint ≥3.

| Category | Score |
|---|---:|
| Massing | 2.5 |
| Openings | 2.5 |
| Features | 2.0 |
| Materials | 2.5 |
| Footprint | 2.5 |
| **Mean** | **2.4** |

Verdict: HELD

Identity: NRHP point in footprint and the west block frontage matches
the historic photo, so identity is plausible; but the stepped
middle/east footprint is modelled as a uniform 4.2 m brick annex with
invented openings — it may be an addition or merged neighbour, and in
the render that unverified annex, not the lodge, dominates the model.

Largest discrepancy: the identifying front facade does not read — the
pale Masonic cross (the building's signature, lettered MASONIC/1906)
is reduced to pale speckles between two oversized arched windows, the
panelled parapet is invisible under a flush dark roof slab, and the
storefront bays are asymmetric/overscaled in the render.

Regression/detail check: stage-3 brick panelization triangulates every
wall and turns display windows/doors into black-and-white bowties —
irregular overlapping openings, a regression. Quoins read as thin pale
strips; chimney is lost against the roof; annex windows/door have no
evidence at all (provisional detail, must not harden into fact).

Fixes:
1. Rebuild the front from the historic photo at correct proportion:
   legible raised pale cross centred between smaller paired arches,
   panelled parapet standing proud of a recessed flat roof, symmetric
   storefront with central door/transom and side lodge door.
2. Fix panelization/texture so brick walls and all openings are clean
   regular rectangles; restore stone quoins/cornice/plinth legibility.
3. Downgrade or separately verify the east annex (height, material,
   openings) against current imagery/nomination when digitized;
   until then keep it visually subordinate and flagged provisional.
4. Verify parapet height (8.4 m vs Overture 6.21 m) and rear/side
   openings from a current photo before any pass.

## Re-judge (stage 5)

Independent re-judge (not sculptor/fixer), 2026-12-30. Evidence: nomination NOT digitized — substitute historic-photo description/history in README only, stage-5 `render.png`; all scores PROVISIONAL. Painter triangulation disregarded as render artifact, not geometry. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **2.90** |

Verdict: HELD (provisional)

## Largest remaining discrepancy

The front is much improved — the pale Masonic cross is now a legible raised feature centred between smaller symmetric arched windows, the storefront is symmetric about the central door, and invented annex/west-wall openings are gone. But the unverified stepped middle/east annex, even lowered and plain, still dominates the footprint area as a vast dark-roofed brick mass whose identity, height and material have no evidence behind them, and the panelled parapet still barely reads against the flush dark roof slab. Parapet height (8.4 m vs Overture 6.21 m), cross lettering, and current facade condition remain unverified without the digitized nomination or current imagery, so no pass is possible on this evidence.

Identity flag: plausible (NRHP point in footprint, west frontage matches historic photo) but annex identity unresolved and anchor unverified; provisional throughout. Improved vs stage 3 (2.40 -> 2.90); no regression — annex downgraded, no new invented detail.
