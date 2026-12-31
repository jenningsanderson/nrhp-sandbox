---
nrhp_ref: '86003763'
name: Blakely, Ross H., House
state: arizona
county: mohave
city: Kingman
address: 519 E. Spring St.
gers_id: 77de07a0-a4a7-48ae-bea3-62609ecdf51f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.04966359
lat: 35.19156082
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003763.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003763.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003763
sculpt: sculpt.py
anchor:
  lon: -114.04966359
  lat: 35.19156082
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000054f190732c835cc050172994859841401ec18d942d835cc01b18d412869841409b1084752d835cc0eb7992cf869841400cf7dbe82d835cc0cd60e70187984140594c6c3e2e835cc0c2a4f8f884984140d065c5cb2e835cc03346353685984140069090372f835cc0648e8aa48298414054c0e2152d835cc0b24577b58198414054f190732c835cc05017299485984140
  bbox:
  - -114.0497569
  - 35.1914584
  - -114.0495881
  - 35.1916201
publishable: false
footprint_problem: wrong-building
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
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003763 — Blakely, Ross H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1897 Ross H. Blakely House, Queen Anne Cottage, 1 story 42x38ft, wood double-ogee board-and-batten, concrete foundation, gables at west and south faces, rolled roof, clapboard under gable, closed eaves, original/aluminum windows, two single doors (north facade and east porch), screened/open original porches framed in; best Queen Anne Cottage in double-ogee board-and-batten (inventory pp.1-2, photo NE). Text not digitized.

## Match decision

Chosen GERS `77de07a0-a4a7-48ae-bea3-62609ecdf51f` v2, score 33.3, dist 6.7 m,
area 157.9 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score33.3 d6.7m area157.9 margin0.4 over near-equal neighbour; nearest<=25m assumptive, identity_held.
Anchor = footprint ring vertex-mean (-114.04966359, 35.19156082), never the NRHP point
(-114.04979978299997, 35.191437078000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.8×11.6 m block on footprint axes (u at 164.9°,
   front at +v), gable_u roof, 1 floor(s), eave 3.6 m / total 6.2 m.
2. Openings/features: front bays [0.2, 0.8], door at t=0.5, 3
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (wrap), documented features in sculpt.py Stage 3,
   foundation band; wall texture board, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): cross-gable wings added at west and south faces with windows, east-porch second door; identity margin 0.4 remains flagged. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86003763 Blakely, Ross H., House

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86003763-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Cross-gables at west and south faces replaced by single gable; identity margin only 0.4 over near-equal neighbour, so footprint may be wrong building
footprintProblem: wrong-building

## Critique
Queen Anne cottage 42x38ft, double-ogee board-and-batten, gables west+south, clapboard under gable, two doors, screened/open porches. Render wrap porch present but massing/roof form wrong and identity unresolved.

## Regression / detail check
Openings regular; silhouette missing cross-gable; porch screening absent.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86003763-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity margin only 0.4 over near-equal neighbour — footprint may be wrong building
footprintProblem: wrong-building

### Critique
Cross-gable wings at west/south faces with windows and east-porch second door fix single-gable massing; Queen Anne cottage porch credible. Roof planes overlap complexly, screened porch/board texture weak.

### Regression / detail check
Cross-gable silhouette improved but roof complexity is a partial regression; openings regular, chimney present.
