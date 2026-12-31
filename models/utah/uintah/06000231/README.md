---
nrhp_ref: 1573017
name: Siddoway, William and Emily, House
state: utah
county: uintah
city: Vernal
address: 1055 N. Vernal Ave.
gers_id: 3cf0c22a-7e9b-43e5-ae93-baa9b23e4913
overture_version: 4
status: held
lon: -109.529488025
lat: 40.471143525
eave_height_m: 6.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000231.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000231.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000231
anchor:
  lon: -109.529488025
  lat: 40.471143525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000063b83a00e2615bc01e8e098c503c4440f66e3d54e4615bc06c596375503c44408b170b43e4615bc08c6a11514c3c4440c2c073efe1615bc0a9dfe0664c3c444063b83a00e2615bc01e8e098c503c4440
  bbox:
  - -109.5295611
  - 40.471079
  - -109.529415
  - 40.4712081
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 22149ed7-b996-4296-a226-e206bb9c3d8a
  judge_agent: f7fa4ac1-d8b8-441b-bdca-45f4138d63f7
  fix_agent: b67cdabb-f4f4-48ad-8174-ee9d536158e1
  rejudge_agent: 0cf56786-5d2b-461d-8f39-fd170f3317cc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 06000231 — Siddoway, William and Emily, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Siddoway House (1898): two-story frame Queen Anne / Victorian Eclectic, drop-novelty siding now white aluminum, stone foundation, central block with projecting bays and two-story octagonal tower wing with pyramidal roof (east/south), hipped-roof wing north, square flat-roof dormer over entrance, wrap-around porch (c.1995) around octagonal wing and front with Eastlake fan brackets, scroll balustrade and lattice, south box bay with three narrow windows, shed dormer west. Granary/barn/sheds not modelled. Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

Point-in-footprint, score 90, 168 m2, 12.4x14.3 m; unambiguous.
Anchor = footprint ring vertex-mean (-109.529488025, 40.471143525), never the NRHP
point [-109.52948486399998, 40.471101849000036]. Footprint 168.2 m2, dist 0.0 m,
score 90.0, sources ['Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-3: chosen GERS used by this model
only (see tranche-ut3.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above
   (`rounds/stage-1.gltf`).
2. Openings/features: doors/windows/bays/porches/towers per Section 7
   and photos (`rounds/stage-2.gltf`).
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/chimneys/buttresses as documented
   (`rounds/stage-3.gltf` = candidate); lettering not modelled.

Heights: eave 6.2 m, total 9.8 m. Eave 6.2/tower cone 9.8 m from photo proportion; Overture 4.6 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

octagonal tower wing raised (cone to 10.2 m) with floor/eave rings and angled-face sash both stories; wrap porch balustrade/brackets made continuous east+south; south box bay projected with three narrow windows; saturated blue glass replaced with neutral dark accent. Regression/detail: Eastlake detail simplified but continuous, openings regular.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 06000231 Siddoway, William and Emily, House (uintah, Utah)

Independent judge (did not sculpt this model), tranche UT-3. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` (uv) and compared with
nomination Section 7 / README evidence and cached nomination photos in
`cache-ut3/` (where digitized; text-only/inference cases noted below).
Note: the PNG renderer ignores the embedded wall texture and shows tan;
materials judged from the glTF texture type/base colours in `sculpt.py`,
not the tan render. Openings/features judged on legibility in the model.

## Scores (each /5)

- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Two-story octagonal tower wing with pyramidal roof and wrap-around Eastlake porch are not legible; blue token windows replace bay rhythm.
footprintProblem: none

## Fix instructions (next round)

- Build octagonal tower wing east/south with pyramidal cap at photo height.
- Wrap porch with slender columns, fan brackets, scroll balustrade/lattice (simplified but continuous).
- Square flat-roof entrance dormer, south box bay three narrow windows, white siding; remove saturated blue glass.
- Re-render from nomination photo viewpoint after fixes; do not add
  complexity without evidence (regression/detail pass per SKILL.md).
- Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model),
tranche UT-3. Rendered `candidate.gltf` (verified identical to
`rounds/stage-5.gltf`) and `rounds/stage-3.gltf` with
`pipeline/render_gltf_png.py`; compared with cache-ut3 nomination
evidence/photos, README evidence, and the prior JUDGE.md above.
Materials judged from sculpt.py texture/base colours (renderer ignores
embedded wall texture). Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Octagonal tower wing with pyramidal roof and wrap porch now read, but bay rhythm is replaced by sparse dark token windows and Eastlake porch detail is thin.
footprintProblem: none
Regression check: Stage 5 tower/porch/balustrade improve identity, no regression; openings remain sparse.
