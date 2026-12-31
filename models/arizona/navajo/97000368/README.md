---
nrhp_ref: '97000368'
name: Ellsworth, Abner, House
state: arizona
county: navajo
city: Show Low
address: 260 N. 8th St.
gers_id: 9659988e-d78d-4a14-aa3f-7f1d9d2e68fd
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity reassigned: nearest merged rejected, 2nd candidate
  fits nomination dims'
lon: -110.0339935
lat: 34.2519715
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000368.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000368.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000368
sculpt: sculpt.py
anchor:
  lon: -110.0339935
  lat: 34.2519715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f08ae07f2b825bc069ab92c83e204140f08ae07f2b825bc0c05ab56b4220414077d844662e825bc0c05ab56b4220414077d844662e825bc069ab92c83e204140f08ae07f2b825bc069ab92c83e204140
  bbox:
  - -110.034082
  - 34.251916
  - -110.033905
  - 34.252027
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity reassigned: nearest merged rejected, 2nd
    candidate fits nomination dims'
  sculptor_agent: 11c365ba-1f7f-4cbf-bf99-28ca97ec883d
  judge_agent: 430f5dde-e041-4890-8faf-dc41155646cd
  fix_agent: 3b9ab810-c5b4-476a-8c49-27e2371aa3dc
  rejudge_agent: 1c6b8797-6d88-43b8-a0fe-fe0905cdfedf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000368 — Ellsworth, Abner, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

Two-story brick Colonial Revival 47x40ft + 24x12ft rear woodframe shed, cross-hipped roof higher cross gables, wood shingles gable ends, wall dormers N/E/W, south full-height recessed porch (4 square posts, pediment cross-gable, 2nd-story sleeping porch/balustrade), NE 1-story porch, 2/2 windows. Photo 1 viewed (vacant/boarded then).

## Match decision

Chosen GERS `9659988e-d78d-4a14-aa3f-7f1d9d2e68fd` v2, score 23.6, dist 16.4 m,
area 199.8 m², sources OpenStreetMap, Microsoft ML Buildings. Nearest candidate rejected: 360.5m2 L-shaped merged/oversize vs 47x40ft=175m2. Chosen 2nd score23.6 dist16.4m area199.8, 16.3x12.3m fits house+shed; identity_held, extant status to verify by judge.
Anchor = footprint ring vertex-mean (-110.0339935, 34.2519715), never the NRHP point
(-110.03398350599997, 34.25217512900008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.3×12.3 m frame (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/sign bands as documented; lettering not modelled.
5. Fix round (stage-5): plain hip replaced by cross-hipped roof with higher N-S and E-W cross gables with wood-shingle (roof-mat) gable ends, E/W openings moved from bbox frame onto modelled walls, NE porch added, dormers offset from cross gables. Regression check: no added complexity without evidence; openings verified on modelled walls.

Heights eave 6.6 m / total 10.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 97000368 Ellsworth, Abner, House

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7 / description and Photos PDF page 1 from cache-az1-3 (100012635: not digitized, README web summary only), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py and README match decision. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Note: render tool ignores wall texture, so materials scored from sculpt.py WALL/TEXTURE values. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: cross-hipped roof with higher cross gables and wood-shingle gable ends modelled as a plain hip roof
footprintProblem: none

## Critique
Two-story brick Colonial Revival block, symmetrical fenestration, full-height south porch with four posts, sleeping-porch balustrade, pediment cross-gable over porch, wall dormers and rear shed match much of the description. Main roof character, NE porch and gable-end shingles are missing, porch decks read scaffold-like, and match is a second candidate by size convergence (identity held, extant status noted unverified by sculptor).

## Regression / detail check
Windows regular; silhouette plain hip vs cross-gables; dormers present, no chimney modelled.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model). Evidence: BRIEF.md judge/fix brief, prior JUDGE.md, README evidence/match/fix round, nomination Text/Photos from cache-az1-3 (100012635 not digitized), stage-5 (= candidate.gltf, hash-verified) and stage-3 renders via pipeline/render_gltf_png.py. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: cross-hipped roof with higher cross gables is present but roof planes read messy in render; south porch decks scaffold-like and match is second candidate by size convergence
footprintProblem: none

### Critique
Two-story brick Colonial Revival, symmetrical fenestration, full-height south porch/sleeping porch, wall dormers, NE porch and rear shed broadly match evidence.

### Regression / detail check
Plain-hip regression addressed, E/W openings on walls; dormers offset from cross gables, gable-end shingle material coded, no detached openings.
