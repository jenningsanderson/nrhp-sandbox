---
nrhp_ref: '88000233'
name: International House
state: arizona
county: gila
city: Globe
address: 636--638 N. Broad St.
gers_id: 10d82455-e153-48e6-aba6-49bc5a2e81a8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity held merged block; photos not digitized
lon: -110.7899023
lat: 33.40006133
eave_height_m: 7.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000233.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000233.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000233
sculpt: sculpt.py
anchor:
  lon: -110.7899023
  lat: 33.40006133
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000008e8f16678cb25bc023ba0ca430b340406dc5a3f988b25bc0f78a130434b340407c3892158db25bc070e4cb553db34040e022410290b25bc09be5b2d139b34040699082a790b25bc0d188e30a39b3404076d146648eb25bc0aa07718a33b340409f083df68eb25bc0c8c4f70f33b34040d5d97f538eb25bc0b12c3d3f31b340409a7f4f078db25bc0f834272f32b340408e8f16678cb25bc023ba0ca430b34040
  bbox:
  - -110.790079
  - 33.3999219
  - -110.7896103
  - 33.4003093
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity held merged block; photos not digitized
  sculptor_agent: bd86b984-7925-448f-acd4-6307c451df4f
  judge_agent: e324324a-a598-434a-af2a-85ab17254fb1
  fix_agent: 96663fce-a392-4e88-b8de-0dc9732a97be
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000233 — International House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied after HELD verdict; awaiting independent re-judge.

## Evidence

1902 two-story adobe/pressed-metal vernacular Neoclassical Revival, documented approx 80x75 ft, only extant Globe pressed-metal second-story facade with floral jamb/entablature pattern, cast-iron piers (gunite-covered), recessed offset entries with display windows, shed/built-up roof, central pediment removed. Photos PDF not digitized; text only.

## Match decision

Chosen GERS `10d82455-e153-48e6-aba6-49bc5a2e81a8` v2, score 38.0, dist 2.0 m,
area 971.7 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Score 38.0 dist 2.0m but area 971.7m2 merged block vs documented ~557m2; modelled documented block within footprint, flagged merged.
Anchor = footprint ring vertex-mean (-110.7899023, 33.40006133), never the NRHP point [-110.78968453799996, 33.39996697400005].
Identity flag: identity_held: merged footprint; photos not digitized.

## Model / stages / palette / heights

1. Massing: footprint-rooted 24×23 m block on footprint axes (u at 126.6°, front at +v), shed roof.
2. Openings/features: 2 floor(s), 6 front bays, 5 side bays, rect openings per Section 7/photos.
3. Refinement: band, sign, steps as documented; lettering not modelled.

Heights eave 7.0 m / total 8.0 m from nomination form and photo proportion.
Palette wall [0.78, 0.7, 0.58, 1], roof [0.5, 0.46, 0.42, 1], texture stucco. Gaps/inference flagged above;
unseen elevations follow documented rhythm. Mapillary not used.

## Stage-5 fix

Pressed-metal second-storey facade panel with floral jamb strips, entablature band with disc ornaments, cast-iron front piers, recessed offset display entries; invented sign band and ribbed shed roof removed for flat built-up roof behind parapet (pediment correctly absent). Text-only evidence. Regression: upper bays regular, side windows reduced.
Saved `rounds/stage-5.gltf` (= candidate.gltf); no-arg run verified. JUDGE.md untouched, awaiting re-judge.

## Judge reviews

# Judge — 88000233 International House

Independent judge (did not sculpt), tranche az1-2 Gila. Evidence: cached nomination Text/Photos in cache-az1-2 (Section 7/photos where digitized; text-only/not-digitized labelled in critique), README/sculpt.py, and render of candidate.gltf via pipeline/render_gltf_png.py compared with first nomination photo. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Merged footprint modelled as plain shed-roof block; defining pressed-metal second-storey facade with floral jamb/entablature, cast-iron piers and recessed offset display entries are absent, with an invented sign band (text-only).
footprintProblem: merged

## Critique
- Massing/roof 3/5, openings/bays 3/5, features 2/5, materials/color 3/5, footprint fit 2/5.
- Merged footprint modelled as plain shed-roof block; defining pressed-metal second-storey facade with floral jamb/entablature, cast-iron piers and recessed offset display entries are absent, with an invented sign band (text-only).

## Regression / detail check
Regular two-storey bays plausible; no pediment (correctly removed). Signage band and ribbed shed roof overstate evidence. Window regularity, silhouette details (cross/tower/dormer/chimney/signage as applicable) checked against nomination text/photos; complexity without evidence counted against features/openings above.

## Re-judge (stage-5, independent)
Evidence: BRIEF.md, prior JUDGE.md, README stage-5 fix, cache-az1-2 nomination text/photos (not-digitized/text-only where noted above), and renders of rounds/stage-3.gltf vs rounds/stage-5.gltf (candidate.gltf identical to stage-5) via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Pressed-metal upper facade, floral jambs/entablature, cast-iron piers and recessed offset entries are claimed on the hidden front, but the merged-footprint block remains plain from side/rear and evidence is text-only.
footprintProblem: merged
Regression: invented sign band and ribbed shed roof removed for flat roof behind parapet; upper bays regular, no pediment.
