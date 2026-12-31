---
nrhp_ref: 93000691
name: Central Theater
state: nevada
county: white_pine
city: Ely
address: 145 W. 15th Ave.
gers_id: 54810ced-9205-4d61-b219-63d7e0113e65
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.8832919142857
lat: 39.251030528571434
eave_height_m: 7.0
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000691.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000691.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000691
anchor:
  lon: -114.8832919142857
  lat: 39.251030528571434
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000e3d8c4138bb85cc08ab6bea321a0434077da1a118cb85cc05ad6fd6321a04340308a79b18bb85cc0bb18b95d1ea04340dbecfe6783b85cc04380c28f20a04340c396c39382b85cc0f4dc425722a043400ae764f382b85cc005e09f5225a04340b98729368bb85cc0cae7cbc122a04340e3d8c4138bb85cc08ab6bea321a04340
  bbox:
  - -114.883549
  - 39.2509267
  - -114.8829698
  - 39.251139
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 4ebc4abd-c5a7-48c2-9289-ea4e9dcbc2d1
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000691 — Central Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1939 Central Theater Art Deco tall 1-story rectangular brick, entrance+marquee SE corner stepped marquee vertical neon CENTRAL sign, recessed brick columns horizontal banding chevron capitals, flat roof stepped parapet (Photo 1).

## Match decision

score 63.2 at 0.2m name-sim 0.93 Central Theatre. Chosen 54810ced-9205-4d61-b219-63d7e0113e65 v2, 701.4 m2, dist
0.2 m, score 63.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['dist 0.2m', "name-sim 0.93 'Central Theatre'"]. Anchor = footprint ring vertex-mean (-114.8832919142857, 39.251030528571434),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 46.7x14.4 m
   (frame u at -169 deg) + wings/roof per evidence.
2. Openings/features: 6 front / 2 side bays,
   1 story, principal entry.
3. Materials/refinement: brick texture, palette from text/photos,
   features: parapet, marquee, sign, band, pilasters; sign lettering not modelled.

Heights: eave 7.0 m, total 8.2 m (text/photos;
Overture height 6.557011604309082). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 fix (2026-12-30, per JUDGE.md)

Entrance, full-scale stepped marquee and tall vertical blade moved to SE corner; generic window grid removed (auditorium walls blank, small high vents only); recessed brick columns, horizontal banding, chevron capitals, stepped parapet rising to entrance corner. 46.7 m length retained as footprint-rooted.

Same-agent regression/detail check (not independent, no new scores): stage-5 render compared with stage-3; window regularity/bay rhythm and silhouette details checked against nomination text; no generic all-elevation grid reintroduced, no regular windows made irregular. Status remains held pending independent re-judge.

## Judge reviews

# Judge review — 93000691 Central Theater

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.5, openings/bays 2.0, features 2.0, materials/color 3.0, footprint fit 3.5 (mean 2.60)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Identity features are token: stepped marquee and vertical CENTRAL blade are tiny/misplaced at the far end, leaving a 46.7 m blank brick shed with generic windows the theater does not have.

Fixes for next round:
- Place entrance+stepped marquee at SE corner at full scale; tall vertical sign blade above it
- Remove generic side/front window bays; recessed brick columns, horizontal banding, chevron capitals, stepped parapet
- Verify 46.7 m length vs footprint/theater plan; auditorium walls largely blank

## Stage-5 fix (2026-12-30)

Entrance, full-scale stepped marquee and tall vertical blade moved to SE corner; generic window grid removed (auditorium walls blank, small high vents only); recessed brick columns, horizontal banding, chevron capitals, stepped parapet rising to entrance corner. 46.7 m length retained as footprint-rooted.

Regression/detail pass by the fixing agent (same-agent, labelled as such; NOT an independent re-judge and no new scores claimed): stage-5 candidate rendered and compared with stage 3 for over-complication/regression, window regularity and silhouette details. Verdict remains **HELD** pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.0, openings/bays 2.5, features 3.5, materials/color 3.0, footprint fit 3.5 (mean 3.10)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Stepped marquee and vertical blade now present but blade is short/red and parapet stepping weak; long auditorium remains a low blank shed with dark sloped-looking roof plane.
