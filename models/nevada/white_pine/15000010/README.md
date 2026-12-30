---
nrhp_ref: 15000010
name: Nevada Northern Railway--McGill Depot
state: nevada
county: white_pine
city: McGill
address: 1 N. Ave. K
gers_id: c3afd6bc-4084-40d8-a7ae-7a02a197d128
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.774658425
lat: 39.403633400000004
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000010.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000010.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000010
anchor:
  lon: -114.774658425
  lat: 39.403633400000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f187fab891b15cc0362ed27aaeb3434084df3c8b94b15cc0e8d209b2afb3434006a1174996b15cc08d64ea09a6b34340a9e9697693b15cc0dbbfb2d2a4b34340f187fab891b15cc0362ed27aaeb34340
  bbox:
  - -114.7747977
  - 39.4034675
  - -114.7745192
  - 39.4037993
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 4ebc4abd-c5a7-48c2-9289-ea4e9dcbc2d1
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000010 — Nevada Northern Railway--McGill Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). Combination depot 1.5-story rectangular concrete-block (alternating courses), dual-pitched hipped roof wide eaves knee brackets on cast plinths, gabled dormers E/W pair 2/2 sash, dark green standing-seam roof, freight platform S half, large freight doors, hopper windows freight room. Photos PDF not digitized (placeholder); Text photos embedded.

## Match decision

score 90 point-in-footprint. Chosen c3afd6bc-4084-40d8-a7ae-7a02a197d128 v1, 523.2 m2, dist
0.0 m, score 90.0, sources ['OpenStreetMap'], evidence
['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean (-114.774658425, 39.403633400000004),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 31.3x14.3 m
   (frame u at -106 deg) + wings/roof per evidence.
2. Openings/features: 7 front / 3 side bays,
   1 story, principal entry.
3. Materials/refinement: ashlar texture, palette from text/photos,
   features: dormers2, brackets, platform, freightdoors; sign lettering not modelled.

Heights: eave 4.4 m, total 7.0 m (text/photos;
Overture height None). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 fix (2026-12-30, per JUDGE.md)

Enlarged E/W gabled dormers with paired sash, wide dual-pitch hip eaves, knee brackets on cast plinths; freight south half (large freight doors, hopper windows, platform south half only with ramps) differentiated from passenger north half; concrete-block ashlar texture.

Same-agent regression/detail check (not independent, no new scores): stage-5 render compared with stage-3; window regularity/bay rhythm and silhouette details checked against nomination text; no generic all-elevation grid reintroduced, no regular windows made irregular. Status remains held pending independent re-judge.

## Judge reviews

# Judge review — 15000010 Nevada Northern Railway--McGill Depot

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 3.0, openings/bays 2.5, features 3.0, materials/color 3.0, footprint fit 3.5 (mean 3.00)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Long depot massing and green hip roof are right, but dormers are miniature, knee brackets/platform are token, and freight vs passenger ends are not differentiated (7 identical bays both sides).

Fixes for next round:
- Enlarge E/W gabled dormers; wide eaves with knee brackets on cast plinths
- Differentiate freight half: large freight doors, hopper windows, platform along south half only
- Concrete-block alternating-course texture/colour instead of ashlar

## Stage-5 fix (2026-12-30)

Enlarged E/W gabled dormers with paired sash, wide dual-pitch hip eaves, knee brackets on cast plinths; freight south half (large freight doors, hopper windows, platform south half only with ramps) differentiated from passenger north half; concrete-block ashlar texture.

Regression/detail pass by the fixing agent (same-agent, labelled as such; NOT an independent re-judge and no new scores claimed): stage-5 candidate rendered and compared with stage 3 for over-complication/regression, window regularity and silhouette details. Verdict remains **HELD** pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.5 (mean 3.30)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Long green-hipped depot, dormers and platform now read, but knee brackets are token and freight vs passenger ends remain weakly differentiated.
