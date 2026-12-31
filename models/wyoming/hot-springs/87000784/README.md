---
nrhp_ref: '87000784'
name: US Post Office--Thermopolis Main
state: wyoming
county: Hot Springs
city: Thermopolis
address: 440 Arapahoe St.
gers_id: ca2fb6fd-3084-41f9-a7eb-69367f09b227
status: finished
held_reason: null
lon: -108.2097828
lat: 43.64751842
eave_height_m: 6.4
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000784.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000784.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000784
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.2097828
  lat: 43.64751842
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000d0000007677f8c66b0d5bc007ebff1ce6d245402dd6cb4a6e0d5bc090a0f831e6d245405c7171546e0d5bc0c11660c4e3d24540a94d9cdc6f0d5bc07a50f5d0e3d24540b5858cec6f0d5bc01c12adcbdfd24540572767286e0d5bc03a596abddfd24540d4a46f2d6e0d5bc03bbbc678ded24540c9e880246c0d5bc09ac3ff67ded24540ab8aba206c0d5bc0cfbc1c76dfd24540829e17386a0d5bc0c3842c66dfd24540e2a650276a0d5bc062e014b1e3d24540dbb232d06b0d5bc0afd980bee3d245407677f8c66b0d5bc007ebff1ce6d24540
  bbox:
  - -108.2099563
  - 43.6474123
  - -108.2096041
  - 43.64765
publishable: true
---

# 87000784 - US Post Office--Thermopolis Main

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**. Nomination
Text+Photos PDFs digitized and read/viewed (cache-first, NPS pdfhost);
Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: one story on a raised basement with attic behind the parapet
  (1933, Neo-Classical); seven-bay south front - five central
  semicircular-arched bays in a slightly projecting buff-limestone salient
  divided by six flat fluted Ionic pilasters, broken-pediment entry
  frontispiece with urn and fanlight, Palladian sash; red-brick end wings
  each with one flat-arched window, limestone quoins; balustraded limestone
  parapet over centre, solid brick over wings; low truncated hipped red
  quarry-tile roof, five front dormers, three dormers each side, paired +
  triplet rear dormers; granite entry steps, lamp standards; identical
  four-bay side facades; rear loading vestibule/platform, three loading
  bays, two window bays each side.
- Photos 1+3 viewed: front elevation as described, dormer rhythm, side
  elevation with four windows and three dormers, chimneys.

## Match decision

Top candidate `ca2fb6fd` accepted: score 38.4 with margin, 1.6 m from the
NRHP point, Overture name 'Thermopolis Post Office', 537.3 m2. Footprint
shape corroborates identity exactly: 28.4 x 14.7 m main block, central
salient projecting south, loading vestibule projecting north. Anchor
unverified.

## Stages

1. Massing: main block + limestone salient + rear loading vestibule,
   parapet, hipped tile roof, front/side dormers, chimneys.
2. Openings/features: five arched central bays (entry + fanlight), six
   pilasters, wing windows, basement windows, four-bay sides, rear
   windows, three loading doors, granite steps, lamp standards.
3. Materials/refinement: entablature + limestone basement bands,
   balustraded parapet, corner quoins, sill panels, stepped broken
   pediment + urn, loading canopy/platform; red-brick texture, buff
   limestone trim. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Red brick wings/sides, buff limestone salient/trim, red quarry-tile roof,
dark sash. Parapet 6.4 m, roof 8.9 m, chimneys 9.6 m (photo proportion;
Overture height 5.51 m); vestibule 4.2 m.

## Gaps

- Rear dormers (paired + triplet) not modelled; broken pediment stepped
  approximation; lettering, Ionic capital and keystone detail simplified.
- Heights from photo proportion, not surveyed.

## Stage 5 fix round (2026-12-30, pending-rejudge)

Judge (stage 3): mean 3.2 HELD; largest discrepancy roof/parapet
(tall steep hip swallowing parapet, tiny sunk dormers, balustrade
wrongly over brick wings), panelization bowties, invisible
pilasters, broken pediment at fanlight height.
Fixes: roof rebuilt as a low truncated hipped tile roof (flat top
8.15 m, was ridge 8.9 m) set back behind the parapet, segmented
planes; five front + three-per-side dormers enlarged/proud in the
slope, rear paired + triplet dormers added; balustrade centre only
(front + returns), solid brick parapet with limestone coping over
wings; pilasters prouder with capitals/bases, quoins prouder;
broken pediment + urn rebuilt above the entry arch, clear of the
fanlight; chimneys lowered to 9.3 m; fine panelization
(2.4 -> 0.7 m) for continuous brick/limestone and regular
arched/sash/basement openings. Regression/detail check: dormer
rhythm regular, no invented ornament beyond nomination/photos.
Skipped: surveyed height verification (judge fix 4) -- parapet
6.4 m / roof 8.15 m remain photo-proportion estimates vs Overture
5.51 m; salient projection kept from footprint. Lettering/Ionic
capital detail still simplified.
Candidate = `rounds/stage-5.gltf`, status **PENDING-REJUDGE**.

## Judge reviews

# Judge — 87000784 US Post Office--Thermopolis Main (Hot Springs)

Independent judge (not the sculptor), 2026-12-30. Evidence: nomination
Section 7 and Photos 1–6 in the NPS cache, README, sculpt.py,
render.png, rounds/stage-1–3.gltf presence. Pass bar: mean ≥3.5, no
category <3, Footprint ≥3.

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 4.0 |
| **Mean** | **3.2** |

Verdict: HELD

Identity: secure — named Overture match, footprint salient/vestibule
shape corroborates the nomination, seven-bay front with five arched
limestone bays and brick wings is recognisable. Closest of this batch,
but below the bar.

Largest discrepancy: roof/parapet — the nomination/photos show a low
truncated hipped tile roof set behind a balustraded limestone parapet
with a proud row of five front dormers; the model has a tall steep
red hip (to 8.9 m) swallowing the parapet, with tiny dormers sunk in
the slope, so the attic storey reads as a barn roof, not a parapet
attic. Balustrade is also wrongly continued over the brick wings,
where the nomination says solid brick parapet.

Regression/detail check: stage-3 panelization makes basement/side
windows black-and-white bowties and triangulates brick/limestone —
regular sash rhythm degraded. Six pilasters are same-material as the
salient and invisible; broken-pediment boxes sit at fanlight height
(z 3.85–4.15 over the 3.7–5.1 fanlight) with a floating urn column,
not a pediment over the entry; rear paired/triplet dormers missing
(acknowledged); lamp standards/steps present but crude.

Fixes:
1. Flatten/truncate the hip, set it back behind a legible parapet
   (balustraded centre, solid brick wings), enlarge and raise the
   five front + three-per-side dormers to the photographed rhythm;
   add rear paired/triplet dormers.
2. Make pilasters, entablature, quoins and keystones read against the
   salient; rebuild broken pediment + urn above the entry arch, clear
   of the fanlight.
3. Fix panelization/texture: clean regular arched/sash/basement
   openings, continuous brick vs buff limestone, no bowties.
4. Re-check salient projection and heights against photos (parapet
   6.4 m / roof 8.9 m vs Overture 5.51 m) before re-judging.

## Re-judge (stage 5)

Independent re-judge (not sculptor/fixer), 2026-12-30. Evidence: Section 7, Photos 1 and 3, stage-5 `render.png`; painter triangulation disregarded as render artifact, not geometry. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.50** |

Verdict: PASS (borderline, exactly at the bar)

## Largest remaining discrepancy

The stage-5 fixes land: the roof is now a low truncated hip set behind the parapet, five front plus three-per-side and rear paired/triplet dormers are present in regular rhythm, the balustrade is confined to the limestone centre with solid brick parapet over the wings, and the broken pediment with urn sits above the entry arch clear of the fanlight. It only just passes because the red tile roof still reads as a large plain slab from above, dormer caps are crude pyramids with small glazing, the balustrade and six pilasters remain barely legible against the salient, and heights (parapet 6.4 m / roof 8.15 m vs Overture 5.51 m) are still photo-proportion estimates, not surveyed. Lettering and Ionic/keystone detail remain simplified.

Identity flag: secure named match, footprint salient/vestibule shape corroborates the nomination; anchor unverified only. Improved vs stage 3 (3.20 -> 3.50); no regression — opening rhythm regular, no invented ornament.
