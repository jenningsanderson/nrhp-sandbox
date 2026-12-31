---
nrhp_ref: '73000009'
name: Old Narragansett Church
state: rhode-island
county: Washington
city: North Kingstown
address: 60 Church Lane, Wickford
gers_id: 417a0296-f0b2-4b2f-a63f-6411d622c9b6
overture_version: 3
status: held
lon: -71.44946026
lat: 41.57313474
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000009.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000009.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000009
sculpt: sculpt.py
anchor:
  lon: -71.44946026
  lat: 41.57313474
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000f00c6487c2dc51c04780892e5ec944408f29690fc5dc51c03bec74d65dc94440ddf4c2f8c4dc51c030e8ce5d5cc94440cba0dae0c4dc51c019ac38d55ac9444061246a58c2dc51c025404d2d5bc94440f00c6487c2dc51c04780892e5ec94440
  bbox:
  - -71.4495276
  - 41.5730845
  - -71.4493619
  - 41.5731867
publishable: false
held_reason: reassigned to named church footprint by name/size convergence, unsure-match;
  identity provisional
review_status: sculptor only - awaiting independent judge; no score claimed
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: reassigned to named church footprint by name/size convergence, unsure-match;
    identity provisional
  sculptor_agent: 657db26d-d1c2-4e99-81c7-1f9e3141e4a5
  judge_agent: c70a1f7a-0aba-4428-a1e6-4773c57f6d10
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000009 — Old Narragansett Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- 1707, moved 1800 to Wickford; simple well-proportioned 2.5-storey timber-framed clapboard structure, gable roof, rectangular meeting-house plan, pulpit on long north wall opposite entrance.
- South front: two windows either side of central doorway, four second-storey windows just below roofline evenly spaced (photo p.1 shows five upper sash); north similar; each end two windows per storey with small circular window centred under roof peak.
- Georgian rounded window heads/keystones, classic cornice mouldings, doorway with flanking pilasters and highly arched broken segmental pediment with rosettes.

## Match decision

Reassigned to named 417a0296 'Old Narragansett Episcopal Church' score 20.5 dist 55.8m area 130.1m2 (13.8x11.3m, church-scale) by name/size convergence; rejected nearest 911d3882 (27.2, 12.8m, 13.7m2 shed-scale) and 97d845fd (12.6m2) as outbuildings, and e15e7e7e unnamed neighbour. NRHP point is lane/burying-ground scale, not footprint centre; identity flagged reassigned.
Chosen GERS 417a0296-f0b2-4b2f-a63f-6411d622c9b6 (Overture version 3, score 20.5,
dist 55.8m, area 130.1m2). Anchor = footprint ring vertex-mean
(-71.44946026, 41.57313474), never the NRHP point (-71.44915817599997, 41.57261543100003).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 9.0m from 2.5 storeys and south photo; Overture height 6.24m corroborates eave.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text. No
Mapillary imagery used, so no Mapillary attribution applies.

## Judge reviews

# 73000009 — Old Narragansett Church — Independent Judge

Final scores: 4/4/3.5/4/3.5 = 3.8
Verdict: PASS
Largest discrepancy: The broken segmental pediment over the door is simplified to stacked slabs, losing its high arch and rosettes.
footprintProblem: unsure-match

Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD. Scores are massing/openings/features/materials/footprint, 0.5 steps, 1-5. Independent judge; sculpt.py/README.md not edited. Evidence: README match decision, nomination Section 7 text and main photo(s) in cache-washington-3, render.png.

## Justification

- Massing 4: simple 2.5-storey rectangular meeting-house block with gable roof matches Section 7 and south photo p.1; proportions and eave/ridge heights credible.
- Openings 4: south front correctly has central door, two arched windows each side and five upper sash as in photo (text says four, photo five); ends have two windows per storey plus circular window under peak per text.
- Features 3.5: pilaster boxes, cornice band, steps and disc windows present; pediment is slab-like, keystones/rosettes and rounded-head detail absent.
- Materials 4: pale/white clapboard and dark shingle roof match photo.
- Footprint 3.5: PROVISIONAL identity — reassigned 55.8 m to named 'Old Narragansett Episcopal Church' footprint (130.1 m2, church-scale) rejecting shed-scale nearest candidates; name/size convergence is strong but not verified, hence unsure-match.

## Regression / detail pass

No over-complication; regular sash kept regular and arched lower windows distinct from square upper sash, as documented. Only simplification is pediment silhouette.

## Concrete fixes

1. Model arched broken segmental pediment profile with central tablet/rosette blocks instead of stacked slabs.
2. Add keystone blocks over arched windows and deepen cornice moulding.
3. Verify named footprint identity against aerial/address before treating match as confirmed.
