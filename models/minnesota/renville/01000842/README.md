---
nrhp_ref: 01000842
name: Heins Block
state: minnesota
county: renville
city: Olivia
address: 102-104 N. 9th St.
gers_id: 6016477c-e2e3-4f70-9299-a4c08f19a784
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: merged 1127m2 footprint, inferred SE sub-polygon'
lon: -94.9900449
lat: 44.77673837
eave_height_m: 11.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000842.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000842.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000842
sculpt: sculpt.py
anchor:
  lon: -94.9900449
  lat: 44.77673837
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bcc9141857bf57c06bef5355686346406ee7b11c57bf57c0b5f8b946706346401195a1855fbf57c050bd7f3d7063464052561d835fbf57c075a50aeb6b634640f3ee231260bf57c0e1e533ea6b634640fe0f0b1060bf57c071f4424b68634640bcc9141857bf57c06bef535568634640
  bbox:
  - -94.9902387
  - 44.7766203
  - -94.9896908
  - 44.7768639
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: merged 1127m2 footprint, inferred SE
    sub-polygon'
  sculptor_agent: mn14 50b89f2e
  judge_agent: mn14 judge 0c88e5df (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000842 — Heins Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1896 three-story pressed red brick, 82x55ft, flat roof, brick parapet, dentiled cornice, yellow limestone trim/sills, limestone foundation. East 9th St facade: formal bank entry south half (granite columns, 6 steps, arched, BANK lintel), hardware storefront north half, central stair door; upper floors 4 pairs double-hung, outer pairs arched (deeply arched 3rd). South Lincoln Ave facade >80ft, 4 pilasters, Peoples Bank stained-glass arched window at east end, paired end windows, 3-window middle sections. Photos: bank entry, south facade, Peoples Bank window viewed.

## Match decision

Chosen GERS `6016477c-e2e3-4f70-9299-a4c08f19a784` v2, score 90.0, dist 0.0 m,
area 1127.4 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, margin 75.8 over next; BUT area 1127m2 vs documented ~419m2 - footprint merges Heins with adjacent commercial buildings west/north. Modelled SE sub-polygon 25.0x16.8m (=82x55ft) anchored on east+south footprint edges; identity_held, subdivision inferred.
Anchor = footprint ring vertex-mean (-94.9900449, 44.77673837), never the NRHP point [-94.98995518499999, 44.776626812000075].

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.3×26.8 m frame (u at 0.2°),
   roof/massing per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: trim/bands, porch/balcony/portico, chimneys, signs as documented
   (Stage 3); lettering not modelled.

Palette wall [0.55, 0.3, 0.24, 1] / roof [0.35, 0.33, 0.32, 1] / accent [0.85, 0.78, 0.6, 1],
texture brick. Heights eave 11.0 m / total 11.6 m
from nomination + photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 01000842 Heins Block

Independent judge (mn14 retry2), not the sculptor. Local only; sculpt.py not edited.

Scores: 4/3/3/4/2 = 3.2
Verdict: HELD
Largest discrepancy: Overture footprint is merged with neighbours (1127 m2 vs documented 82x55 ft / ~419 m2); model is an inferred SE sub-polygon, and south-facade bay rhythm is sparse/irregular versus the photo
footprintProblem: too-big

Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
Nomination Section 7 + Photos (bank entry, south facade, Peoples Bank window) in cache-mn14; candidate render viewed. Three-story pressed-brick massing with flat roof/parapet, arched upper window pairs, limestone trim and stepped bank entry with columns read well; BANK lintel lettering and stained-glass Peoples Bank window are not reproduced, and the long south facade's pilaster/3-window sections are under-articulated. Identity is confident (score 90.0, point-in-footprint) but the footprint itself merges adjacent commercial buildings, so placement/extent rests on the inferred subdivision anchored to the east+south edges.

## Regression/detail check
Stage-3 candidate compared with nomination text/photos: window regularity and bay rhythm checked per elevation; silhouette details (tower/finial, dormers, chimneys, signage, balcony/portico, dome/eagle where documented) verified against evidence above; no complexity added without evidence was credited, and absent lettering/pattern detail is recorded as a discrepancy rather than assumed present.
