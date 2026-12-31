---
nrhp_ref: '100001716'
name: Lincoln Jackson School
state: new-mexico
county: curry
city: Clovis
address: 206 Alphon St.
gers_id: 82c33227-f312-4a13-81ea-36c9bd3edbb3
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.22587662999999
lat: 34.400285185
eave_height_m: 4.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001716.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001716.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001716
sculpt: sculpt.py
anchor:
  lon: -103.22587662999999
  lat: 34.400285185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000f0cb4f6070ce59c0206926ce403341403d7d04fe70ce59c0cd6acbca40334140d858d30671ce59c0ef1a99ec443341408e661b6e76ce59c06c6a8fcd4433414017050b7176ce59c02f7ab82e46334140efdcc5457fce59c0b8d38cfb453341404ee5fe347fce59c09f4ec3013e3341401f251bb47cce59c0810706103e33414008e34cb87cce59c0f7031e18403341400c772e8c74ce59c086ec1747403341401e9d048074ce59c077514f7a3a33414083adc89e73ce59c0f4ce577f3a3341401856968d73ce59c0e6255a4d32334140e3cfa6d972ce59c0cee38b5132334140cb8dd8dd72ce59c07a692f47343341406dea97e370ce59c0092417523433414014e74dea70ce59c08495af7037334140ea3c2afe6fce59c00113b875373341405c994b0570ce59c071d696f03a33414002f2255470ce59c04757e9ee3a334140f0cb4f6070ce59c0206926ce40334140
  bbox:
  - -103.2265181
  - 34.3999726
  - -103.2255855
  - 34.4005793
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001716 — Lincoln Jackson School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

Sprawling one-story International Style L-shaped school: 1952 gymnasium, 1954 classroom building and 1956/1961/1962/1965 additions, flat roofs, brick/stucco, ribbon windows, muralled entrance and taller gym block.

Nomination availability: Photos PDF not digitized; photos embedded in Text PDF and viewed there. Mapillary not used for this model.

## Match decision

candidate 1: GERS `82c33227-f312-4a13-81ea-36c9bd3edbb3` v3, score 24.6, dist 15.4 m, area 2431.8 m², sources Microsoft ML Buildings.

Reassignment: rejected nearest 128.5 m2 small building as too small/temporary-classroom scale; chosen 2431.8 m2 sprawling school complex 15.4 m away.

Anchor = primary footprint ring vertex-mean (-103.22587662999999, 34.400285185), never the NRHP point
(-103.22598999999997, 34.40013800000003).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 0° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 4.2 m / total 8.6 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Flat roofs become hip planes; ribbon windows, muralled entrance and taller gym hierarchy are not legible in embedded photos.

Stage-5 changes: segmented flat roof caps with parapets on all masses (no hip read); continuous ribbon-window bands with mullions on classroom wings; taller gym with clerestory and ground ribbons; mural geometry panels and canopy posts at entrance; brick/stucco. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Gym hierarchy made legible: taller gym given bold parapet cap, large clerestory and ground window grids on south and east faces and entry doors; muralled entrance enlarged with full-height mural panels and canopy; ribbon window bands extended to the remaining classroom wings with regular mullions. Merged-footprint subdivision remains provisional. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: merged school complex; internal layout provisional. Classroom/gym subdivision within merged footprint is provisional; murals simplified to accent panels.

## Judge reviews

None yet — awaiting independent judge.
