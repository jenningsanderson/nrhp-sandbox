---
nrhp_ref: '83002087'
name: I.O.O.F. Building of Buffalo
state: oklahoma
county: harper
city: Buffalo
address: 110 W. Turner St.
gers_id: 568ffed5-e902-4756-b0ca-d3c7a0eba447
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held reassigned, top candidate merged;
  depth short of nomination
lon: -99.6315424
lat: 36.8352271
eave_height_m: 7.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002087
sculpt: sculpt.py
anchor:
  lon: -99.6315424
  lat: 36.8352271
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b2c92b2169e858c065cd23dae96a424033993b446de858c00597d8c6e96a4240153b75406de858c03c6e5397e76a4240956b651d69e858c09ba49eaae76a4240b2c92b2169e858c065cd23dae96a4240
  bbox:
  - -99.6316691
  - 36.8351926
  - -99.6314157
  - 36.8352616
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held reassigned, top candidate merged;
    depth short of nomination
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002087 — I.O.O.F. Building of Buffalo

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1917 two-story red-brick Plains Commercial IOOF/Journal building, 100x25 ft, stepped battlement parapet with yellow-brick courses/squares, IOOF sign between two second-floor sash windows, recessed corner entry, clerestory over display window, tall narrow triple-hung window, projecting neon sign; photos confirm narrow facade, deep plain side walls.

## Match decision

Chosen GERS `568ffed5-e902-4756-b0ca-d3c7a0eba447` v1, score 30.7, dist 9.3 m,
area 165.9 m², sources OpenStreetMap.
REJECTED top candidate d5543966 (465 m2, 25.9x26.2 m merged square, score 37.1) as merged neighbours; chose 568ffed5 dist 9.3 m, 7.4 m width = nomination 25 ft facade, 22.5 m deep (short of 100 ft, rear may be separate); score 30.7; identity_held reassigned.
Anchor = footprint ring vertex-mean (-99.6315424, 36.8352271), never the NRHP point
(-99.63177234099999, 36.835194741000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.4×22.5 m block (centre offset 0.0,-0.0 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 7.4 m / total 8.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): stepped battlement, IOOF/clerestory/neon signs, deeper red brick. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 83002087 I.O.O.F. Building of Buffalo
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/2/2 = 2.2
Verdict: HELD
Largest discrepancy: chosen footprint depth 22.5m short of documented 100ft and identity_held reassigned (score 30.7); stepped battlement parapet, IOOF sign, clerestory and neon sign absent, red brick renders pale
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Narrow 25ft facade/deep plain side walls are correct in proportion, but recessed corner entry, display window and tall triple-hung window do not read; only two side windows visible.
Regression/detail check: Windows regular sparse, no spurious dormers/chimney; parapet/signage silhouette missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2/2.5/3/2 = 2.50
Verdict: HELD
Largest discrepancy: chosen footprint depth 22.5m short of documented 100ft and identity_held reassigned (score 30.7); stepped battlement parapet, IOOF sign, clerestory and neon sign absent, red brick renders pale
footprintProblem: too-small
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (stepped battlement, IOOF/clerestory/neon signs, deeper red brick). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
