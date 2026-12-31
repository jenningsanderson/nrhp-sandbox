---
nrhp_ref: '83002361'
name: Boussuet, Birdie, Farm
state: idaho
county: lincoln
city: Richfield
address: W of Richfield
gers_id: 651ddea7-92af-4502-8b2b-87584b904f11
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.190664725
lat: 43.03173545
eave_height_m: 3.1
total_height_m: 4.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002361.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002361.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002361
sculpt: sculpt.py
anchor:
  lon: -114.190664725
  lat: 43.03173545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ec415255328c5cc0e0f7ca170f844540f8489407338c5cc01b4cc3f0118445404a3e1b5e358c5cc0d4e7b4b810844540099744ac348c5cc09a93bcdf0d844540ec415255328c5cc0e0f7ca170f844540
  bbox:
  - -114.1907573
  - 43.0316734
  - -114.1905721
  - 43.0317975
footprint_problem: one-of-several
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002361 — Boussuet, Birdie, Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photos from north viewed: low one-story lava-rock house approx 30x38 ft, shallow gable roof enclosed eaves, white-painted shingles in gables above low rubble walls, full outset porch from gable front with shallower/lower gable roof, plain bargeboard, full stone corner columns and half-columns with battered square wood columns flanking centered entrance, porch framed in sides with window each side, two sets of square-paned horizontal windows in left side wall, other windows 1-over-1 sash with wood lintels; farm barn deteriorated (not modelled).

## Match decision

Chosen GERS 651ddea7-92af-4502-8b2b-87584b904f11 v4, score 37.8, dist 2.2 m, area 125.8 m2, Overture 2026-12-16.0. Score 37.8, dist 2.2 m; 12.4x10.4 m / 126 m2 outline converges with house + outset porch; second candidate e1421a06 (184 m2, dist 7.1 m) rejected as barn/merged, not the house. One-of-several: barn not modelled.
Anchor = footprint ring vertex-mean (-114.190664725, 43.03173545), never the NRHP point
(-114.19078396399999, 43.03176103100003).
Footprint problem: one-of-several.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 19°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: plain sash/arch/shop/door openings at documented
   counts and bay rhythm; no X/star fan geometry, no lettering, no statue.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers and
   documented features seated/grounded; wall baseColorFactor set to the
   documented wall colour (not beige).

Heights eave 3.1 m / total 5.35 m from nomination form,
documented dimensions and photo proportion.
Wall [0.27, 0.23, 0.2, 1], roof [0.37, 0.33, 0.29, 1], accent [0.08, 0.11, 0.14, 1], texture stone.
Gaps: Porch front taken as +u gable end; square-paned side windows plain.

## Stage 5 fix (2026-12-31, after HELD stage-3 judge 3/2/3/2/3 = 2.60)

Roof lowered to low shallow gable (total 6.2 to 5.35 m, porch gable likewise); white-painted shingle gables on house and porch; stone half-columns and pale battered columns strengthened. One-of-several: deteriorated barn unmodelled.
footprintProblem: one-of-several. Candidate equals `rounds/stage-5.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.

## Stage 6 targeted fix (2026-12-31, after independent re-judge)

Roof lowered to low shallow gable: eave 3.1 m, ridge 4.75 m (rise 1.65 m; chimney 5.35 m), porch gable 2.9-3.7 m. White-painted shingle gables in near-white trim [0.94,0.93,0.89] with dark shingle course lines on house and porch gables. E/W inward-offset fix + proud openings: centred porch-front door (1.3 m) and flanking windows now visible between stone half-columns/battered white columns; framed porch side walls added with their windows (previously floating); rear windows added. Render-verified 4 azimuths z-buffered: shallow roof, white gables and porch door visible. One-of-several: deteriorated barn unmodelled. footprintProblem: one-of-several.
Candidate equals `rounds/stage-6.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.

## Judge reviews

Judged: rounds/stage-3.gltf (independent judge, 4 rotations vs nomination text/photos)
Scores: 3/2/3/2/3 = 2.60
Verdict: HELD
Largest discrepancy: Roof is too steep/tall for the low shallow-gabled house and white gable shingles are absent
footprintProblem: one-of-several
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Roof remains too steep/tall for the low shallow-gabled house, white gable shingles barely read, and porch-front door is hidden behind a blank wall
footprintProblem: one-of-several
Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: White-painted shingle gables read only as thin eave strips, not gable triangles, and the porch interior is a blank white box obscuring the centred door
footprintProblem: one-of-several
