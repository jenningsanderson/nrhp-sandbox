---
nrhp_ref: '76000037'
name: Belton Court
state: rhode-island
county: Bristol
city: Barrington
address: Middle Hwy.
gers_id: 407ad3ce-5207-41a2-905f-c8b7b3eddc11
overture_version: 4
status: held
lon: -71.33237122727273
lat: 41.760221618181816
eave_height_m: 8.0
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000037.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000037.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000037
sculpt: sculpt.py
anchor:
  lon: -71.33237122727273
  lat: 41.760221618181816
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000ede016e247d551c0956247e350e14440767f06e547d551c0830bc39151e144404aa6f9194dd551c01ea2766451e14440b5cf19074dd551c0a90df38a4ce14440879c082c4ad551c01a811da44ce144400a1f00274ad551c0e52bdc4d4be144408286489748d551c03325485b4be1444093c3279d48d551c0a36428dd4ce1444018f66a3645d551c0fc9584fa4ce1444066d8cd3145d551c0b02c87cc4be144402b7e9de543d551c03ee76ed74be14440725b11eb43d551c0b52b3e4f4de14440d23b702942d551c02ca4575e4de14440f6b52e3542d551c06626625b50e14440d9e7d61041d551c0cb619c6450e1444026ca390c41d551c013b875374fe1444044e3e4d940d551c03d3723394fe14440269c27e840d551c06a6798da52e14440b40bbc4942d551c0b22d03ce52e1444002ee1e4542d551c0bec74f9951e144408f6be80b46d551c01298987851e1444065ec3a0a46d551c0a19a37f350e14440ede016e247d551c0956247e350e14440
  bbox:
  - -71.3328309
  - 41.7601106
  - -71.3320832
  - 41.760341
publishable: false
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; complex partial: north living wing only modelled; east/west
  wings and library not modelled'
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; complex partial: north living wing only modelled;
    east/west wings and library not modelled'
  sculptor_agent: 13ca682f-2f7f-499a-9dd0-4a0ed951681c
  judge_agent: 78e283ea-5b69-4154-a0d5-c243c948fae3
  fix_agent: 103dad3d-b0a3-4285-8cda-c29fdcf95a25
  rejudge_agent: fd7ab70b-7c42-40c8-bd78-ea248aa1648b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000037 — Belton Court

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (Section 7 read; nomination photos viewed)

- U-shaped complex facing south, built in stages 1905-28, rough granite masonry, segmental relieving arches, steep red-tiled gables, parapet gable ends with chimneys.
- 1905-06 east wing 2.5 stories, three cross-gable pavilions on east front, dormer bank behind, wraparound porch/porte cochere. 1927-28 larger north/west addition forms U court facing south, same massing/height/material, more medieval.
- North living wing: long gabled structure broken by two cross-gable pavilions front and rear; courtyard side pavilions flank crenellated central section fronted by stone porte cochere; four-story crenellated tower at northeast corner containing water tank. Western section stables/domestics; connecting one-story corridor and story-and-a-half library between wings.
- Photos: p.1 courtyard from south (north wing centre, tower right-of-centre, east wing right); east wing from southeast with stone porch, dormers, gable chimney.

## Match decision

COMPLEX, partial model: reassigned from top candidate bfedb602 (score 67.7, 303.4m2) which is only the north fragment of the 1905 east wing, and baccdd8e (59.0, south fragment of same wing) - modelling either fragment alone would misrepresent the building. Chosen 407ad3ce score 47.5 dist 22.5m polygon-overlap 1.00 area 957.2m2, the complete 1927-28 north living wing including NE tower and courtyard projections, the largest and most identifiable single building of the U. East wing, west stable wing (292bf4b3/b0f6d505 fragments) and connecting library are NOT modelled and are flagged here; identity of modelled wing confident, complex completeness partial. Anchor = footprint ring vertex-mean (-71.33237122727273, 41.760221618181816),
never the NRHP point (-71.3320440067023, 41.75999065458847).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 8.0m (2.5-3 stories), ridge 12.0m, four-story tower 15.0m with crenellation to 16.0m; Overture height 7.88m for this footprint corroborates eave.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is not modelled.

## Stage-5 fix round (judge HELD, 2.80) — PARTIAL COMPLEX

Largest discrepancy stands and is kept prominent: only the 1927-28 north
wing is modelled. The east wing, west stable wing and connecting
library/corridor are NOT modelled — this record carries no footprints/GERS
for them and GERS/footprint were not to be changed this round, so modelling
them would have meant inventing footprints; the model must not be presented
as Belton Court whole (status/quality fields in front matter untouched, to
be kept held/partial by the coordinator). Within the north wing: NE tower
made compact/square in plan (6.7x6.8 m at the NE corner, was a 6.8x12.2 m
slab) with crenellated parapet, dark flat cap (no red roof slab) and arched
tower windows; invented regular dormer banks removed (dormer bank is
documented on the unmodelled 1905 east wing, not evidenced on the north
wing); windows given segmental-arch openings and the long-elevation grid
thinned; parapet gable end (west, stepped to the slope) and gable-end
chimneys at west/east and pavilion gables replace the ridge chimneys;
porte cochere centred between the courtyard pavilions (centre u=-6.7 m, no
longer overlapping the east pavilion) with stone arch opening under the
crenellated central section. Regression check vs stage-3: crenellation kept
(not finial/spire), no dormers or signage invented, regular-but-reduced
window rhythm. Unimplemented: east/west/library wings (reason above) and
wraparound porch/glass section (belongs to the unmodelled east wing).
Verified `uv run python sculpt.py` exit 0, `rounds/stage-5.gltf` =
candidate, rendered and compared with stage-3 and nomination photos
(courtyard view; east-wing view). Front-matter quality/status untouched.

## Judge reviews

# Judge — 76000037 Belton Court (independent, did not sculpt)
Final scores: 3/2.5/3/3.5/2 = 2.80
Verdict: HELD
Largest discrepancy: Only the 1927-28 north wing is modelled — east wing, west stable wing and connecting library of the U-shaped complex are missing, so this is a partial complex, not Belton Court whole.
footprintProblem: partial

## Per-category justification
- Massing/roof 3: Long gabled north wing, two courtyard cross-gable pavilions, crenellated centre/porte cochere and NE tower are recognisable; tower is a long slab (6.8x12.2 m) rather than a compact four-storey tower, main roof is one huge red plane, parapet gable ends absent.
- Openings/bays 2.5: Regular invented window grid on both long elevations, plain rectangular windows without segmental relieving arches, pavilion/tower windows sparse; dormer banks (5 south/4 north) are regular inventions — dormer bank is documented on the unmodelled 1905 east wing, not evidenced this way on the north wing.
- Features 3: Crenellated tower/central section and stone porte cochere present; porte cochere overlaps east pavilion zone, chimneys sit on ridge (3) rather than parapet gable-end chimneys, no wraparound porch/glass section (east wing, unmodelled).
- Materials/color 3.5: Rough granite beige-grey walls and steep red tile roof read well; masonry texture/contrast flat, tower roof red slab inside crenellation looks unfinished.
- Footprint fit 2: Modelled wing footprint is the largest identifiable building and identity of that wing is confident, but as a model of the NRHP complex it is explicitly partial (957 m2 north wing only).

## Identity / regression-detail
Partial-complex concern is explicit and correctly flagged in README; not wrong-footprint for the north wing, but incomplete for the listed complex. Regression/detail: uniform dormers/windows are complexity without evidence; crenellation is correct (not finial/spire), chimneys/dormers need evidence-based placement.

## Concrete fix instructions
1. Either model east wing + west stable wing + connecting library/corridor as additional footprints, or keep partial status prominent in index/README quality fields — do not present as complete.
2. Make NE tower compact/square in plan with proper crenellated parapet and arched tower windows; remove red roof slab look.
3. Remove or evidence-base the regular dormer banks on the north wing; add segmental arches over windows/doors and parapet gable ends with gable chimneys.
4. Fix porte cochere position between pavilions (not overlapping east pavilion) with stone arch opening.

## Re-judge stage-5 (independent, did not sculpt or fix)
Re-judge scores: 3.5/3/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: Only the 1927-28 north wing is modelled — east wing, west stable wing and connecting library/corridor of the U-shaped complex are missing, so this remains a partial complex, not Belton Court whole.
footprintProblem: partial

Justification: Massing 3.5 — within the north wing, long gabled range, two courtyard cross-gable pavilions, crenellated centre and now-compact square NE tower read well against the courtyard photo; main roof is still one huge red plane. Openings 3 — segmental-arch openings and a thinned long-elevation grid replace the invented dormer banks (correctly removed); rhythm still partly invented. Features 3.5 — crenellated tower with dark flat cap and arched windows, porte cochere centred between pavilions with stone arch, parapet gable end and gable-end chimneys replacing ridge chimneys. Materials 3.5 — granite walls (darker grey than stage-3) and steep red tile roof read well; masonry flat. Footprint 2 — modelled wing identity confident, but as a model of the listed complex it is explicitly partial.
Prior discrepancy fixed? No — largest discrepancy stands by design (no footprints/GERS for the other wings in this record, inventing them would be worse); all within-wing concrete items (tower, dormers, arches, parapet/chimneys, porte cochere) are fixed.
Regressions vs stage-3: None material; removing dormer banks is evidence-based simplification, crenellation kept (not finial/spire), no signage invented. Darker walls slightly reduce opening legibility. Candidate verified identical to rounds/stage-5.gltf; rendered rejudge-render.png and compared with stage-3 and nomination courtyard photo. Keep held/partial prominent in index/README quality fields; do not present as complete.
