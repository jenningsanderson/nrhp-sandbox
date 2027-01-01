---
nrhp_ref: '01000264'
name: VanMeter, Garrett, House
state: west-virginia
county: hardy
city: Old Fields
address: Off Reynolds Gap Rd.
gers_id: ba48b8ec-1a57-4a43-8420-967ac2694a54
overture_version: 2
status: finished
held_reason: null
lon: -78.93684408
lat: 39.13731866
eave_height_m: 7.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000264.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000264.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000264
anchor:
  lon: -78.93684408
  lat: 39.13731866
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000faac7ce0f4bb53c065d4c62297914340d6a24ff5f5bb53c005f467e4989143403460353bf7bb53c024e53801979143408e4f125cf6bb53c09059ac97959143404641f0f8f6bb53c0840d4faf9491434059b21996f5bb53c01aed026f92914340ed9c6681f6bb53c03f9b0b129191434017ac8262f5bb53c093437a408f9143404dabd7e3f4bb53c0cee561fc8f914340dcdb8882f4bb53c08134ad5e8f9143400cc28135f3bb53c05c3eed4b91914340b96466b0f3bb53c0bb5a93139291434042791f47f3bb53c0df8c9aaf92914340cae02879f5bb53c06cc5484096914340faac7ce0f4bb53c065d4c62297914340
  bbox:
  - -78.9369648
  - 39.1371842
  - -78.9367193
  - 39.1374784
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000264 — VanMeter, Garrett, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage 4 = independent judge gate, no geometry change; stage-5 = candidate, held pending independent re-judge).

## Evidence

Section7: ca.1830 two-story brick, stone foundation, Flemish front/American elsewhere, side-gable standing-seam metal, corbeled brick cornice, interior end chimneys N/S, two-story rear ell 3ft lower, 1-story brick summer kitchen north of ell, centered portico east, five-bay front 9/6 first 6/6 second, basement windows. Footprint 328m2 complex; model main+rear ell+summer kitchen.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/01000264-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 90.0, dist 0.0m, area 328.3m2, name None, evidence ['point-in-footprint', 'dist 0.0m']; flag: complex footprint main+ell+kitchen.
Anchor = footprint ring vertex-mean (-78.93684408, 39.13731866), never the NRHP point [-78.93681772199994, 39.13721415200007].
Footprint 328.3 m2, dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (brick), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 7.0 m, total 9.6 m. 2 stories + side gable; ell 0.9m lower per text.
No Mapillary used. Fixer did not judge; held pending independent re-judge.

4. Judge gate: independent judge HELD, mean 3.40 (3.5/3.5/3.0/4.0/3.0); largest discrepancy: centered east portico barely visible at edge and main side-gable roof reads overly steep/rotated against ell
5. Stage-5 fix: Centred east portico enlarged and widened (pediment, entablature, 4 columns with capitals, raised deck, fanlight) so it reads on the five-bay front; main/ell roof pitch lowered to the photographed side-gable; interior end chimneys moved to the gable ends; corbeled brick cornice with brackets, basement windows, summer-kitchen chimney. Complex/merged footprint - held.

## Stage-5 fix (fixer did not judge)

Centred east portico enlarged and widened (pediment, entablature, 4 columns with capitals, raised deck, fanlight) so it reads on the five-bay front; main/ell roof pitch lowered to the photographed side-gable; interior end chimneys moved to the gable ends; corbeled brick cornice with brackets, basement windows, summer-kitchen chimney. Complex/merged footprint - held.

`candidate.gltf` = `rounds/stage-5.gltf` (hash-verified); `render.png` rebuilt from the stage-5 candidate. Status remains **held** pending independent re-judge - no self-judge, no score claimed for the fix.

## Judge reviews

# Independent Judge — 01000264 VanMeter, Garrett, House

Independent judge (did not sculpt). Reviewed README evidence, render.png, sculpt.py and cache-wv8 specs.
Rubric: Massing / Openings / Features / Materials / Footprint, each /5. Pass: mean >= 3.5, no score < 3, footprint >= 3.

Two-story brick main block, lower rear ell and one-story summer kitchen all present, five-bay rhythm and end chimneys; complex footprint.

Final scores: 3.5/3.5/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: centered east portico barely visible at edge and main side-gable roof reads overly steep/rotated against ell
footprintProblem: merged
