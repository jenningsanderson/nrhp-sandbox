---
nrhp_ref: '86001179'
name: Ziemer, Charles, House
state: arizona
county: mohave
city: Kingman
address: 507 E. Oak St.
gers_id: d6299b12-3109-4d0a-ad70-6ca3fd9b6563
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.0509374
lat: 35.19077379
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001179.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001179.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001179
sculpt: sculpt.py
anchor:
  lon: -114.0509374
  lat: 35.19077379
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c65c082843835cc0bcdb06ff6c984140c673113a43835cc0cf04792c6c9841406699ea6e43835cc0f27e37386c98414037887bd143835cc07841e9b06798414032ba72ac41835cc06c7fc234679841402c2b4d4a41835cc0e7bc10bc6b9841409dfa9bab41835cc00432e0d16b9841409de3929941835cc0f2086ea46c984140c65c082843835cc0bcdb06ff6c984140
  bbox:
  - -114.0510143
  - 35.1906496
  - -114.05086
  - 35.1908263
publishable: false
footprint_problem: too-big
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

# 86001179 — Ziemer, Charles, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

Charles Ziemer House, Neo-Colonial influence cottage, 1 story 32x35ft, wood double-ogee board-and-batten, pyramidal corrugated-metal roof over wood shingles, boxed eaves, 2/2 double-hung early and 1/2 windows, offset entry in porch with original door, recessed porch beveled posts, later concrete porch deck; best example of pyramidal-roof double-ogee house (inventory pp.1-2, photo NE). Text not digitized.

## Match decision

Chosen GERS `d6299b12-3109-4d0a-ad70-6ca3fd9b6563` v2, score 24.1, dist 15.9 m,
area 209.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. chosen idx1 score24.1 d15.9m area209.8 west fitting 507 E Oak address order, named Thomas E. Price Law Offices; top candidate 42002ba5 is duplicate of 86001177 (531 E Oak) rejected. Assumptive, identity_held.
Anchor = footprint ring vertex-mean (-114.05093740, 35.19077379), never the NRHP point
(-114.05070668699994, 35.19064802400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.7×12.0 m block on footprint axes (u at 172.1°,
   front at +v), pyramid roof, 1 floor(s), eave 3.6 m / total 6.8 m.
2. Openings/features: front bays [0.25, 0.78], door at t=0.55, 3
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (recessed), documented features in sculpt.py Stage 3,
   foundation band; wall texture board, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): model cut to 32x35ft, beveled porch posts, concrete deck, board-and-batten verticals; assumptive footprint remains. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001179 Ziemer, Charles, House

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001179-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Assumptive idx1 footprint 209.8m2 vs 32x35ft plan (top candidate was duplicate of 86001177)
footprintProblem: too-big

## Critique
Neo-Colonial cottage, pyramidal corrugated-metal roof, double-ogee board-and-batten, 2/2 windows, offset entry in recessed porch with beveled posts. Render pyramid+recessed porch credible; board texture/colour plain, identity uncertain.

## Regression / detail check
Windows regular; pyramid silhouette correct; beveled posts not legible.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001179-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Assumptive footprint 209.8m2 vs 32x35ft plan (top candidate duplicate of 86001177)
footprintProblem: too-big

### Critique
Model cut to 32x35ft with beveled porch posts, concrete deck and board-and-batten verticals; pyramidal corrugated-metal roof and recessed porch credible. Board texture/colour plain, deck reads black.

### Regression / detail check
No complexity regression; pyramid silhouette correct, windows regular, beveled posts legible at front.
