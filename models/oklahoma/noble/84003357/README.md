---
nrhp_ref: '84003357'
name: Morrison Baptist Church
state: oklahoma
county: noble
city: Morrison
address: 202 3rd St.
gers_id: 01e88bf9-d24a-4576-87df-0d40f255af1d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.00783952
lat: 36.29893518
eave_height_m: 4.7
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003357.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003357.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003357
sculpt: sculpt.py
anchor:
  lon: -97.00783952
  lat: 36.29893518
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000071e9f3ac7f4058c04bda9e6a3e264240240791b17f4058c032e884d041264240fbe93f6b7e4058c01aa6b6d4412642404ee89a6e7e4058c03685df974426424036165e937f4058c0e386849444264240547424977f4058c0ffc1d19f4726424065f0e65f814058c0ed84f29947264240dc51f75c814058c0bf4e4585452642407641333e824058c06b50ea81452642402343d83a824058c0ae03311a4326424005d1a45e814058c06d42b51c4326424029345a58814058c0399dbf643e26424071e9f3ac7f4058c04bda9e6a3e264240
  bbox:
  - -97.0079494
  - 36.2987791
  - -97.007716
  - 36.2990608
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003357 — Morrison Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1903 Morrison Baptist Church one-story Carpenter Gothic clapboard, original 30x44 ft central N-S gable, intersecting 12x26 ft west gable, south facade double door in bell tower, pointed-arch windows/tracery/hood moulds, round gable openings, fish-scale tower trim, tent-roof belfry with finial/original bell, 1960s 12x30 ft flat-roof east addition. Photos viewed.

## Match decision

Chosen GERS `01e88bf9-d24a-4576-87df-0d40f255af1d` v4, score 16.1, dist 23.9 m,
area 394.0 m², sources Microsoft ML Buildings. nearest 23.9m score16.1 area394m2 oversize/complex vs church+addition; assumptive <=25m 202 3rd St, identity_held.
Anchor = footprint ring vertex-mean (-97.00783952, 36.29893518), never the NRHP point
(-97.00776249299997, 36.29856471700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.5×16.5 m block on footprint axes
   (u at 180°, front at +v, centre offset 1,-2 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): reseated pointed-arch windows on nave side walls, lowered/distinguished east flat-roof addition, added hood moulds and eave band; complex/assumptive footprint remains held.
   Regression check vs stage-3: no added complexity without nomination/photo
   evidence; window regularity and silhouette details retained.

Heights eave 4.7 m / total 8.8 m from nomination dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 84003357 Morrison Baptist Church
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-1 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/4/3/2 = 3.2
Verdict: HELD
Largest discrepancy: oversize/complex footprint 394m2, assumptive identity (score 16.1, 23.9m); pointed-arch windows float in render and east flat-roof addition merges into massing
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Carpenter Gothic church with intersecting gables, bell tower, tent-roof belfry with finial and clapboard walls matches photo well in form. Identity/footprint risk keeps it held despite good silhouette.
Regression/detail check: Pointed windows regular, belfry finial correct, no spurious dormers/chimney; tracery/hood moulds simplified.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: oversize/complex footprint 394m2, assumptive identity (score 16.1, 23.9m); pointed-arch windows float in render and east flat-roof addition merges into massing
footprintProblem: complex
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (reseated pointed-arch windows on nave side walls, lowered/distinguished east flat-roof addition, added hood moulds and eave band; complex/assumptive footprint remains held). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
