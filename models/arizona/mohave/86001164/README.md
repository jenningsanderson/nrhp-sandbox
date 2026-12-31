---
nrhp_ref: '86001164'
name: Masonic Temple
state: arizona
county: mohave
city: Kingman
address: 212 N. Fourth St.
gers_id: eee08939-6b55-4531-8d1b-4097aa7c21ac
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05252704
lat: 35.19021822
eave_height_m: 7.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001164.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001164.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001164
sculpt: sculpt.py
anchor:
  lon: -114.05252704
  lat: 35.19021822
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e498767b5a835cc03136be405a984140a53d6f745f835cc0a2eb67565b9841409373bdc85f835cc0c72f174c57984140d2cec4cf5a835cc0577a6d3656984140e498767b5a835cc03136be405a984140
  bbox:
  - -114.0527212
  - 35.190131
  - -114.0523976
  - 35.1902874
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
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

# 86001164 — Masonic Temple

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1939 Masonic Temple, Federal Moderne (WPA Moderne), 2 stories 110x50ft, concrete, flat built-up roof flat parapet, steel casement 4-lite in row with 2-lite over front, recessed double doors center, circular windows at 2nd story over entry, concrete hoods over windows, pilasters at entry, carved door frames (inventory pp.1-2 + extra photo pages, photo NE). Text not digitized.

## Match decision

Chosen GERS `eee08939-6b55-4531-8d1b-4097aa7c21ac` v1, score 106.7, dist 0.0 m,
area 383.0 m², sources ['OpenStreetMap']. score106.7 point-in-footprint named Masonic Lodge area383 rect13.8x27.9.
Anchor = footprint ring vertex-mean (-114.05252704, 35.19021822), never the NRHP point
(-114.05259106699998, 35.190153174000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.8×27.9 m block on footprint axes (u at -97.5°,
   front at +v), flat roof, 2 floor(s), eave 7.4 m / total 8.0 m.
2. Openings/features: front bays [0.18, 0.82], door at t=0.5, 6
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (none), documented features in sculpt.py Stage 3,
   foundation band; wall texture stucco, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): depth extended toward 110ft plan, front pilasters, concrete hoods over casement rows, paired circular windows, carved-frame recessed double doors. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001164 Masonic Temple

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001164-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Model depth 27.9m vs form 130x50ft; front pilasters, concrete window hoods and carved door frames weak
footprintProblem: none

## Critique
Federal Moderne, 2-story concrete, flat parapet, steel casement rows, recessed double doors, circular 2nd-story windows over entry. Render flat block, side casement rows and circular window present; identity strong (named, point-in) but footprint shorter than inventory length.

## Regression / detail check
Openings regular; circular window correct silhouette detail; hoods/pilasters simplified.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001164-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Side casement openings small/sparse and front detail bowtie; depth extension toward 110ft plan strains footprint fit
footprintProblem: none

### Critique
Front pilasters, concrete hoods, paired circular windows and carved-frame recessed double doors now visible; flat parapet 2-story concrete massing and named identity strong. Roof dark slab, hoods crude.

### Regression / detail check
Circular-window silhouette correct; openings regular. No regression beyond crude front detail.
