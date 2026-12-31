---
nrhp_ref: '70000011'
name: Bristol County Courthouse
state: rhode-island
county: Bristol
city: Bristol
address: High St.
gers_id: 0fd919a0-0f40-46cd-8690-95682ca20569
overture_version: 1
status: held
lon: -71.27068225
lat: 41.663550375
eave_height_m: 10.2
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000011.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000011.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000011
sculpt: sculpt.py
anchor:
  lon: -71.27068225
  lat: 41.663550375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f241cf6655d151c00e2db29defd444405264ada154d151c0404d2d5bebd44440471e882c52d151c0abcfd556ecd44440ace3f8a152d151c0f70489edeed444405abdc3ed50d151c00e2db29defd44440ee06d15a51d151c0d88349f1f1d44440ff3d78ed52d151c090d78349f1d44440a60c1cd052d151c01aa721aaf0d44440f241cf6655d151c00e2db29defd44440
  bbox:
  - -71.2708375
  - 41.6634325
  - -71.2705645
  - 41.6636335
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; assumptive nearest-footprint match score 30.3 dist 9.7m High
  St frontage; identity provisional
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; assumptive nearest-footprint match score 30.3 dist 9.7m High
    St frontage; identity provisional
  sculptor_agent: 4a062716-7ab7-4081-aa81-664f57088824
  judge_agent: d784f185-f0d3-4dd3-87b9-d063ee2ef901
  fix_agent: eda886cf-b18e-4a41-bdfb-ddcec18430bc
  rejudge_agent: 26104c0d-719d-450c-9c31-a70bd8a42d4f
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000011 — Bristol County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1816 stone faced with brick, now stucco with pink-tan painted stone trim, dressed stone quoins/lintels; central portion gabled (ridge east-west), three bays wide, three storeys (third diminished), main entrance west.
- Extends north and south in two two-storey portions with hipped roofs halved against higher gabled centre; square wooden tower of two railed stages surmounting centre, octagonal belfry/cupola with arched louvred openings and concave conical pagoda roof.
- Shallow wooden porch at west entrance beneath large rusticated arched Gothick window with colonettes/interlaced mullions; louvred shutters on other windows. Photos pp.1,3 viewed (entrance detail, west facade).

## Match decision

Chosen 0fd919a0 score 30.3 dist 9.7m area 261m2, nearest footprint <=25m on High St frontage, flagged assumptive per rule; L-shaped outline (west block + rear east block) fits courthouse plan. Rejected 90841dec (28.2m) and others as neighbours across street. Identity: assumptive but convergent.
Chosen GERS 0fd919a0-0f40-46cd-8690-95682ca20569 (Overture version 1, score 30.3,
dist 9.7m, area 261.4m2). Anchor = footprint ring vertex-mean
(-71.27068225, 41.663550375), never the NRHP point (-71.27087598399999, 41.66337148800005).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Centre eave 10.2m/ridge 12.4m/cupola 17.5m from 3 storeys + 2-stage tower in west photo; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/clock numerals are plain bands/discs, not modelled text.

## Stage-5 fix round (2026-12-30, per JUDGE.md)

Rebuilt tower as two graduated square railed stages (rails on all four
sides each), octagonal belfry with arched louvred openings on all four
faces, and a two-tier concave (pagoda) conical roof. Fenestrated the
rear/east block on east and south faces (was blank); it is kept, not
removed — its historic status remains unverified (judge fix 2 could not be
resolved from the cached nomination text/photos alone, so no mass was
deleted on speculation). Added quoin strips and window lintels, shutters
on all west windows both floors, and porch dentils (ph-1); trim recoloured
pink-tan (0.82,0.66,0.55, painted stone) via post-write material edit in
`sculpt.py`. Rendered and compared with ph-1/ph-3; west bay rhythm
unchanged/regular.

## Judge reviews

# Judge — 70000011 Bristol County Courthouse (independent, did not sculpt)

Final scores: 3.0/3.0/2.5/3.5/3.0 = 3.0
Verdict: HELD
Largest discrepancy: Tower has only one railed stage instead of two, and the large rear/east block is a blank windowless mass.
footprintProblem: merged

Pass bar: mean>=3.5, no category<3, footprint fit>=3. Render: render.png (pipeline/render_gltf_png.py on candidate.gltf); wall texture is not shown by that renderer, so materials judged from sculpt.py palette/texture + glTF materials. Evidence: nomination Section 7 + photos ph-1 (entrance/Gothick window detail), ph-3 (west facade).

## Per-category justification
- Massing/roof 3.0: Higher gabled centre (ridge east-west, diminished third storey) with lower hipped north/south portions halved against it reads correctly from the west. But a large hip-roofed rear/east block, not described in Section 7, dominates the render and dilutes the courthouse form.
- Openings/bays 3.0: West facade five positions with centre Gothick arched window over the door and three third-storey centre windows matches ph-3 rhythm. Side/rear openings are sparse and the east block has no windows at all on its visible faces; shutter placement only on upper west windows.
- Features 2.5: Gothick window, shallow porch with columns/rail, and cupola are present, but the documented square wooden tower of TWO railed stages is modelled as one box stage + rail; octagonal belfry is a plain cylinder with a single arch window (not arched louvred openings on each face), pagoda roof is a plain cone, dressed-stone quoins/lintels are missing.
- Materials/color 3.5: Pale stucco walls and dark roof are right; pink-tan painted stone trim is not differentiated from the cream trim, and shutters read near-black.
- Footprint fit 3.0: Model plan (~267 m2) fills the 261 m2 L footprint, but that includes the undocumented east block; if that block is a later addition/merged neighbour, the historic courthouse is over-extended eastward.

## Identity assessment
Assumptive: score 30.3, 9.7 m, nearest footprint on High St frontage, flagged per rule. Convergence (west facade form, L outline) is plausible, but the east block's identity/status is unverified — treat as possibly merged with an addition or neighbour until checked against the nomination/photos/map.

## Regression/detail check
West bay rhythm regular, no overlapping-window regression. Silhouette detail fails on the tower: two-stage railed tower + octagonal louvred belfry + concave pagoda roof is the landmark silhouette and is under-modelled. No invented signage/ornament.

## Fix instructions
1. Rebuild tower as two graduated square railed stages, then an octagonal belfry with arched louvred openings on all faces and a concave conical (pagoda) roof.
2. Verify the east/rear block: if not part of the historic courthouse, remove or clearly subordinate it; if it is, give it documented fenestration instead of blank walls.
3. Add quoins/lintels in pink-tan, shutters on all west windows, and porch dentil/balcony detail per ph-1.

## Re-judge stage-5 (independent, did not sculpt or fix)
Re-judge scores: 3.0/3.5/3.5/3.5/3.0 = 3.3
Verdict: HELD
Largest discrepancy: Large rear/east hip-roofed block, undocumented in Section 7, still dominates the massing and its identity as historic courthouse vs merged addition/neighbour remains unverified.
footprintProblem: merged

Justification: Massing 3.0 — higher gabled centre with lower hipped north/south portions reads correctly from west (ph-3), but east block dilutes the form. Openings 3.5 — west five positions, centre Gothick window, three diminished third-storey windows; east block now fenestrated east/south (plus pre-existing north), no longer blank. Features 3.5 — tower rebuilt as two graduated square railed stages, octagonal belfry with arched openings on four faces, two-tier concave pagoda roof; quoin strips, lintels, shutters both west floors, porch dentils added; belfry openings not on all eight faces and quoins are plain strips. Materials 3.5 — pale stucco/dark roof, trim recoloured pink-tan painted stone (0.82,0.66,0.55), though applied to all trim including rails/bands. Footprint 3.0 — plan fills 261 m2 L footprint, but includes the unverified east block.
Prior largest discrepancy: partially fixed — one-stage tower and blank east block both corrected in geometry, but east-block identity/status was explicitly not resolved (README stage-5), so merged-footprint concern stands.
Regression: none vs stage-3 description; west bay rhythm regular, tower silhouette improved, no invented ornament. Render: render-rejudge.png from candidate.gltf (= rounds/stage-5.gltf).
