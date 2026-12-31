---
nrhp_ref: '86001175'
name: Walker, O. E., House
state: arizona
county: mohave
city: Kingman
address: 906 Madison
gers_id: cc500704-93f7-4ee7-98b2-dbf2a7d845a8
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.04411619
lat: 35.18443211
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001175
sculpt: sculpt.py
anchor:
  lon: -114.04411619
  lat: 35.18443211
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005264ada1d4825cc0bdf9b2599a97414071f95976d2825cc0b1c1c2499a974140ee76627bd2825cc0b26bd674989741404264ecdfd0825cc08ef11769989741409b6736d9d0825cc04c3ed1d09a9741404763a362d2825cc06fb88fdc9a974140a66bdc51d2825cc0fbfe72d2a0974140524da48fd4825cc09cf639e3a09741405264ada1d4825cc0bdf9b2599a974140
  bbox:
  - -114.044228
  - 35.1843387
  - -114.0439971
  - 35.1845974
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001175 — Walker, O. E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

c.1916 O.E. Walker House, Bungalow, 1 story 48x38ft, native stone common bond, low-pitch hip asphalt roof, open cut rafter ends, 1/1 double-hung discrete windows, central single door under porch, roof extension creates full-length porch on stone columns, gablet with ventilator on front roof slope; only stone bungalow with Neo-Colonial influences (inventory pp.1-2, photo SE). Text not digitized.

## Match decision

Chosen GERS `cc500704-93f7-4ee7-98b2-dbf2a7d845a8` v4, score 90.0, dist 0.0 m,
area 346.2 m², sources ['Microsoft ML Buildings']. score90 point-in-footprint area346.2 rect28.2x21 far larger than 48x38ft plan (merged additions), model inventory-size block, identity_held too-big.
Anchor = footprint ring vertex-mean (-114.04411619, 35.18443211), never the NRHP point
(-114.04412428599994, 35.184448649000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.6×11.6 m block on footprint axes (u at -1.0°,
   front at +v), hip roof, 1 floor(s), eave 3.4 m / total 5.4 m.
2. Openings/features: front bays [0.2, 0.8], door at t=0.5, 3
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (full), documented features in sculpt.py Stage 3,
   foundation band; wall texture stone, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): darker native stone, hip roof extended over full porch on stone columns, gablet/ventilator rebuilt, cut rafters; merged footprint remains. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001175 Walker, O. E., House

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001175-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Footprint 346.2m2 merged additions vs 48x38ft plan, though model itself is inventory-sized
footprintProblem: too-big

## Critique
Native-stone bungalow, low hip roof, cut rafter ends, full-length porch on stone columns under roof extension, front gablet ventilator. Render hip+full porch+gablet match photo well; stone reads tan, rafter ends absent.

## Regression / detail check
Openings regular; gablet silhouette correct; footprint identity is the blocker.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001175-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Merged footprint 346.2m2 vs 48x38ft plan, though model inventory-sized; native stone still tan
footprintProblem: too-big

### Critique
Low hip roof extended over full porch on stone columns, gablet/ventilator rebuilt and cut rafters added; massing/features match photo well. Stone colour/texture and rafter ends weak, openings sparse.

### Regression / detail check
No regression; gablet silhouette correct, windows regular. Footprint identity is blocker.
