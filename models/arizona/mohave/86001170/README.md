---
nrhp_ref: '86001170'
name: Saint John's Methodist Episcopal Church
state: arizona
county: mohave
city: Kingman
address: Spring and Fifth Sts.
gers_id: 9984da7b-4642-448e-bcd4-29ac90ec2b6c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05077932
lat: 35.1912523
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001170.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001170.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001170
sculpt: sculpt.py
anchor:
  lon: -114.05077932
  lat: 35.1912523
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a581c41b3e835cc0b6f3fdd478984140636424d63d835cc072f2c7597d984140a26f1cc242835cc0904df2237e984140e48cbc0743835cc0d44e289f79984140a581c41b3e835cc0b6f3fdd478984140
  bbox:
  - -114.0509662
  - 35.1911875
  - -114.0506492
  - 35.1913495
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001170 — Saint John's Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1917 Saint John's Methodist Episcopal Church, Neo-Classical Revival (Roman), tufa stone, stone foundation, gable composition-shingle roof boxed eaves, leaded double-hung grouped windows with transoms, central entry with pediment frame, 2-leaf doors, sidelights/transom, portico with 6 Tuscan columns on raised podium with pediment, metal cornice, beaded mortar joints, Greek/Roman temple form with side wings (inventory pp.1-2, photo E). Text not digitized.

## Match decision

Chosen GERS `9984da7b-4642-448e-bcd4-29ac90ec2b6c` v2, score 39.9, dist 0.1 m,
area 420.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score39.9 d0.1m area420.6 named Mohave County Health Building (repurposed/merged), margin1.2 over Public Defender footprint; identity_held merged/repurposed.
Anchor = footprint ring vertex-mean (-114.05077932, 35.19125230), never the NRHP point
(-114.05068713899999, 35.19118832700008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.3×24.0 m block on footprint axes (u at -95.6°,
   front at +v), gable_v roof, 1 floor(s), eave 5.2 m / total 8.8 m.
2. Openings/features: front bays [0.2, 0.8], door at t=0.5, 5
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (temple), documented features in sculpt.py Stage 3,
   foundation band; wall texture stone, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): lower side wings with windows, 6 Tuscan columns on raised podium, entablature and pediment, grouped windows, double doors. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001170 Saint John's Methodist Episcopal Church

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001170-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Side wings and pedimented temple front weak; footprint merged/repurposed (Mohave County Health Building, margin 1.2)
footprintProblem: merged

## Critique
Neo-Classical tufa church, gable roof, grouped leaded windows with transoms, 6-Tuscan-column portico on raised podium with pediment, side wings. Render portico columns present but pediment/wings/openings sparse, identity uncertain.

## Regression / detail check
Side bays regular but sparse; portico silhouette partial; cornice/pediment detail missing.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001170-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/4/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged/repurposed footprint, identity margin 1.2 (Mohave County Health Building)
footprintProblem: merged

### Critique
Lower side wings, 6 Tuscan columns on raised podium, entablature/pediment, grouped windows and double doors now give temple-front silhouette. Side grouped leaded windows sparse, tufa stone tan.

### Regression / detail check
Portico detail evidence-based, no regression; pediment/columns correct silhouette, openings regular but sparse.
