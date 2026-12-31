---
nrhp_ref: '75000347'
name: Gila County Courthouse
state: arizona
county: gila
city: Globe
address: Oak and Broad Sts.
gers_id: 0f00162d-54d3-49e3-8062-4446eb5fba64
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.7870103
lat: 33.39623822
eave_height_m: 11.4
total_height_m: 15.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000347
sculpt: sculpt.py
anchor:
  lon: -110.7870103
  lat: 33.39623822
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000029f114cd5eb25bc05cd71eacb5b24040f3c649615eb25bc021f3b7f3b3b24040fc500e0b5ab25bc01fb935e9b6b24040f55cf0b35bb25bc00417d0b0bdb24040edd22b0a60b25bc0065152bbbab24040342669a35fb25bc05422e417b9b2404069087d9f60b25bc025b8ec6bb8b240405ed328c95fb25bc02c6d2700b5b2404029f114cd5eb25bc05cd71eacb5b24040
  bbox:
  - -110.7871474
  - 33.3961167
  - -110.7867458
  - 33.3964139
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: bd86b984-7925-448f-acd4-6307c451df4f
  judge_agent: e324324a-a598-434a-af2a-85ab17254fb1
  fix_agent: 96663fce-a392-4e88-b8de-0dc9732a97be
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000347 — Gila County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied after HELD verdict; awaiting independent re-judge.

## Evidence

Massive coursed cut-stone courthouse approx 80x80 ft, central four-story portion flanked by three-story wings, truncated hipped roof (formerly crenellated), pilasters to ornate frieze/cornice, classical pressed-metal details, third-floor balconies in recesses. Photos viewed.

## Match decision

Chosen GERS `0f00162d-54d3-49e3-8062-4446eb5fba64` v2, score 36.3, dist 3.7 m,
area 731.8 m², name Cobre Valley Center for the Arts, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Score 36.3 dist 3.7m area 731.8m2, now Cobre Valley Center for the Arts (former courthouse); margin 15.0.
Anchor = footprint ring vertex-mean (-110.7870103, 33.39623822), never the NRHP point [-110.78700559999999, 33.39608388100004].
Identity flag: none.

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.7×24.7 m block on footprint axes (u at 22.1°, front at +v), hip roof.
2. Openings/features: 3 floor(s), 7 front bays, 7 side bays, rect openings per Section 7/photos.
3. Refinement: band, balcony, steps as documented; lettering not modelled.

Heights eave 12.5 m / total 15.0 m from nomination form and photo proportion.
Palette wall [0.68, 0.6, 0.5, 1], roof [0.45, 0.42, 0.4, 1], texture stone. Gaps/inference flagged above;
unseen elevations follow documented rhythm. Mapillary not used.

## Stage-5 fix

Central four-storey portion flanked by three-storey wings at documented ~80 ft square (inside oversize footprint); truncated hip with parapet blocks, pilasters, frieze/cornice bands, three recessed third-floor balconies. Regression: single token balcony and uniform hip removed; bays regular per floor.
Saved `rounds/stage-5.gltf` (= candidate.gltf); no-arg run verified. JUDGE.md untouched, awaiting re-judge.

## Judge reviews

# Judge — 75000347 Gila County Courthouse

Independent judge (did not sculpt), tranche az1-2 Gila. Evidence: cached nomination Text/Photos in cache-az1-2 (Section 7/photos where digitized; text-only/not-digitized labelled in critique), README/sculpt.py, and render of candidate.gltf via pipeline/render_gltf_png.py compared with first nomination photo. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Single hipped block loses central four-storey portion flanked by three-storey wings and truncated/crenellated parapet history; pilasters, frieze/cornice and recessed third-floor balconies are token/absent.
footprintProblem: too-big

## Critique
- Massing/roof 3/5, openings/bays 3/5, features 2/5, materials/color 4/5, footprint fit 3/5.
- Single hipped block loses central four-storey portion flanked by three-storey wings and truncated/crenellated parapet history; pilasters, frieze/cornice and recessed third-floor balconies are token/absent.

## Regression / detail check
Stone palette and regular bays plausible; single small balcony is mis-scaled. No invented dormer/chimney/signage. Window regularity, silhouette details (cross/tower/dormer/chimney/signage as applicable) checked against nomination text/photos; complexity without evidence counted against features/openings above.

## Re-judge (stage-5, independent)
Evidence: BRIEF.md, prior JUDGE.md, README stage-5 fix, cache-az1-2 nomination text/photos (not-digitized/text-only where noted above), and renders of rounds/stage-3.gltf vs rounds/stage-5.gltf (candidate.gltf identical to stage-5) via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Central four-storey portion, three-storey wings, pilasters/frieze and recessed balconies are present at documented scale inside the oversize footprint, but truncated-hip/parapet roof geometry remains confused.
footprintProblem: too-big
Regression: uniform hip and single token balcony removed; regular bays per floor, stone palette retained.
