---
nrhp_ref: '86001161'
name: Lovin & Withers Investment House
state: arizona
county: mohave
city: Kingman
address: 722 E. Beale St.
gers_id: 4f5316d6-d59e-4c86-beed-13aeeee9aaf1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.04656566
lat: 35.18824607
eave_height_m: 3.2
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001161.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001161.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001161
sculpt: sculpt.py
anchor:
  lon: -114.04656566
  lat: 35.18824607
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d4f20357f9825cc0ff4701fd199841406e24bf34fb825cc0f8286dbb1a984140380e61a1fb825cc0bed474e2179841400e8c1766fc825cc0d06d783018984140976f229ffc825cc048ecc9b2169841405c6045fcf9825cc03c725aa615984140d4f20357f9825cc0ff4701fd19984140
  bbox:
  - -114.0466688
  - 35.1881607
  - -114.0464685
  - 35.1883158
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001161 — Lovin & Withers Investment House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

c.1914 Lovin & Withers Investment House, Bungalow, 1 story 35x30ft, native basalt stone with tufa foundation, low-pitch gable rolled roof, boxed bracketed broad overhangs, double-hung multi-lite over one, paired and triplet segmental-arched windows, recessed front entry under broad overhang, concrete floor, lattice in gable; only native-stone Craftsman bungalow (inventory pp.1-2, photo SW). Text not digitized.

## Match decision

Chosen GERS `4f5316d6-d59e-4c86-beed-13aeeee9aaf1` v4, score 30.8, dist 9.2 m,
area 183.5 m², sources ['Microsoft ML Buildings']. score30.8 d9.2m area183.5 margin8.8; nearest<=25m assumptive, footprint larger than 35x30ft (enclosed porch/addition), identity_held.
Anchor = footprint ring vertex-mean (-114.04656566, 35.18824607), never the NRHP point
(-114.04640529699998, 35.18815462600003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.7×12.0 m block on footprint axes (u at 166.2°,
   front at +v), gable_u roof, 1 floor(s), eave 3.2 m / total 5.0 m.
2. Openings/features: front bays [0.22, 0.78], door at t=0.5, 3
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (recessed), documented features in sculpt.py Stage 3,
   foundation band; wall texture stone, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): dark native basalt walls with tufa foundation, broad bracketed overhang and recessed entry replacing column-porch read, triplet segmental windows. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001161 Lovin & Withers Investment House

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001161-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/2/3 = 2.60
Verdict: HELD
Largest discrepancy: Dark native basalt stone reads plain tan; recessed entry under broad bracketed overhang replaced by column porch
footprintProblem: none

## Critique
Stone bungalow 35x30ft, low gable rolled roof, broad bracketed overhangs, segmental-arched paired/triplet windows, lattice gable. Render gable+arched side windows present but roof too steep, stone colour/texture lost, identity assumptive and footprint larger than plan.

## Regression / detail check
Arches regular; eave/bracket silhouette missing; lattice absent.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001161-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/2/3 = 2.80
Verdict: HELD
Largest discrepancy: Dark native basalt still reads plain tan; recessed entry still reads as column porch
footprintProblem: none

### Critique
Broad bracketed overhang, recessed entry, triplet segmental windows and tufa foundation added; low gable massing improved. Stone colour/texture and lattice gable not legible, identity assumptive.

### Regression / detail check
No complexity regression; arches regular, eave silhouette improved but brackets weak.
