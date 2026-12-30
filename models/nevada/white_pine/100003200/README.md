---
nrhp_ref: 100003200
name: Lund Grade School
state: nevada
county: white_pine
city: Lund
address: 30 W Center St.
gers_id: 68a6d7b1-e861-464d-863a-7170a750153c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.00846253809524
lat: 38.8582928
eave_height_m: 4.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003200.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003200.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003200
anchor:
  lon: -115.00846253809524
  lat: 38.8582928
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000160000003c3bcf8e8ac05cc0bef50604df6d4340b3237abe8bc05cc0bef50604df6d4340b3237abe8bc05cc0eedbffb6dd6d4340938b31b08ec05cc0b82462a5dd6d4340938b31b08ec05cc08930348ddc6d4340463305218fc05cc08930348ddc6d434093fe5e0a8fc05cc0cd316a08d86d4340246992b38bc05cc0977accf6d76d4340246992b38bc05cc01ec2f869dc6d434007280d358ac05cc0b353bd46dc6d4340ad0dba298ac05cc08c14cac2d76d4340971f138486c05cc08c14cac2d76d4340d90ea1a586c05cc02a560dc2dc6d4340cda5023887c05cc02a560dc2dc6d4340cda5023887c05cc0eedbffb6dd6d4340605c058c89c05cc0eedbffb6dd6d43401391aba289c05cc04150244edd6d4340a2bec0078ac05cc07707c25fdd6d4340b9e985f189c05cc0d01e7931de6d43400742b28089c05cc0bef50604df6d4340a2bec0078ac05cc07615f7c4df6d43403c3bcf8e8ac05cc0bef50604df6d4340
  bbox:
  - -115.0087359
  - 38.858147
  - -115.0082102
  - 38.8583914
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 2.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 4ebc4abd-c5a7-48c2-9289-ea4e9dcbc2d1
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003200 — Lund Grade School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1915 Craftsman 1.5-story grade school, hipped asphalt roof open eaves notched rafter tails, central square cupola bell tower pyramidal roof finial, tall gabled dormers side elevations, 2/2 sash paired, entry concrete-block pilasters cast lintel 'Lund School 1915', additions W.

## Match decision

POLYGON-OVERLAP match: score 30.0 dist 42.7m but polygon-overlap 1.00 and only plausible candidate (next 460m); flagged exception to >=34/<=25 rule. Chosen 68a6d7b1-e861-464d-863a-7170a750153c v2, 797.7 m2, dist
42.7 m, score 30.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['polygon-overlap 1.00 of footprint']. Anchor = footprint ring vertex-mean (-115.00846253809524, 38.8582928),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 30.0x17.0 m
   (frame u at 0 deg) + wings/roof per evidence.
2. Openings/features: 6 front / 3 side bays,
   1 story, principal entry.
3. Materials/refinement: stucco texture, palette from text/photos,
   features: cupola, dormers2, brackets, steps, chimney; sign lettering not modelled.

Heights: eave 4.6 m, total 7.2 m (text/photos;
Overture height 4.290463447570801). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 fix (2026-12-30, per JUDGE.md)

Historic 60x52 ft block + projecting north bay separated from west/SW additions and hyphen (lower masses); centred enlarged square cupola with pyramidal roof/finial, TOTAL reconciled to 9.0 m; tall gabled side dormers, paired 2/2 sash, entry pilasters/cast lintel, rusticated concrete-block (ashlar) texture + stringcourse.

Same-agent regression/detail check (not independent, no new scores): stage-5 render compared with stage-3; window regularity/bay rhythm and silhouette details checked against nomination text; no generic all-elevation grid reintroduced, no regular windows made irregular. Status remains held pending independent re-judge.

## Judge reviews

# Judge review — 100003200 Lund Grade School

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 3.0 (mean 2.60)

footprintFit: 3.0
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Hip roof is too shallow/long and cupola is tiny, off-centre and rises to ~9.9 m vs stated total 7.2 m; tall gabled side dormers and paired 2/2 sash are not readable.

Fixes for next round:
- Enlarge/centre square cupola with pyramidal roof+finial and reconcile TOTAL height metadata
- Add tall gabled dormers on side elevations; paired windows; entry pilasters+cast lintel
- Verify wall material/colour from text (stucco texture assumed); additions west should not merge into main rectangle

## Stage-5 fix (2026-12-30)

Historic 60x52 ft block + projecting north bay separated from west/SW additions and hyphen (lower masses); centred enlarged square cupola with pyramidal roof/finial, TOTAL reconciled to 9.0 m; tall gabled side dormers, paired 2/2 sash, entry pilasters/cast lintel, rusticated concrete-block (ashlar) texture + stringcourse.

Regression/detail pass by the fixing agent (same-agent, labelled as such; NOT an independent re-judge and no new scores claimed): stage-5 candidate rendered and compared with stage 3 for over-complication/regression, window regularity and silhouette details. Verdict remains **HELD** pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 2.5, openings/bays 2.5, features 3.0, materials/color 2.5, footprint fit 3.0 (mean 2.70)

footprintFit: 3.0
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Cupola still tiny against an elongated shallow hip and total height ~9.4 m vs stated 7.2 m; west additions dominate and paired 2/2 sash are sparse.
