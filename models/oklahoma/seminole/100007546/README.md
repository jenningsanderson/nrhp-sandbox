---
nrhp_ref: '100007546'
name: Seminole High School
state: oklahoma
county: seminole
city: Seminole
address: 501 North Timmons St.
gers_id: 98bd2204-5de2-4cdb-97ed-2ff50eef3b17
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 16.3m, 3108m2; NPS not digitized; awaiting
  judge'
lon: -96.67825931
lat: 35.22789937
eave_height_m: 11.5
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007546.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007546.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007546
sculpt: sculpt.py
anchor:
  lon: -96.67825931
  lat: 35.22789937
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000e6a26b706c2b58c07533edac279d4140225ff8776c2b58c0fddf6cce1c9d4140d791d90f672b58c003e55bc41c9d4140ae122c0e672b58c0cddfcecf1e9d4140e42ec214652b58c0e4219dcb1e9d4140baaf1413652b58c066b2c92b219d414031564046652b58c0fb71a02c219d41402b3a483e652b58c07eb559ab2c9d4140732ec555652b58c07eb559ab2c9d4140cc310f4f652b58c085251e50369d4140083653c6642b58c05ba6704e369d4140deb6a5c4642b58c025fd07a2389d4140fe5a03006c2b58c072f673af389d4140f2391c026c2b58c06dfdf49f359d41404078a3456c2b58c06dfdf49f359d41409376fe486c2b58c09a3226b3309d41400460f2f56b2b58c005734fb2309d4140cfbf5df66b2b58c01dfdd41d309d414024ca28e0682b58c00bc0f517309d414018a941e2682b58c0a83407ad2c9d41406515db49692b58c03cf4ddad2c9d4140c4341d4b692b58c05b898a822a9d4140e80d9cd8682b58c0c7c9b3812a9d4140128d49da682b58c063f60da7279d4140e6a26b706c2b58c07533edac279d4140
  bbox:
  - -96.678495
  - 35.22744
  - -96.678025
  - 35.228292
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest 16.3m, 3108m2; NPS not digitized;
    awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100007546 — Seminole High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1930 three-story Art Deco brick/concrete/steel high school by J.O. Parr, expansive front lawn/flagpole/stone retaining wall; NPS PDFs not digitized, Oklahoma Historical Society summary used; bay rhythm inferred, flagged. Cache: cache-ok4-5 (Text/Photos PDFs; not-digitized labelled where applicable).

## Match decision

Chosen GERS `98bd2204-5de2-4cdb-97ed-2ff50eef3b17` v2, score 23.7, dist 16.3 m,
area 3107.9 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 16.3m'].
identity_held: nearest 16.3m, 3108m2; NPS not digitized; awaiting judge. Anchor = footprint ring vertex-mean (-96.67825931, 35.22789937), never the NRHP point [-96.67787499999997, 35.22788300000008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 73.5×42.3 m block on footprint PCA axes (u at -81.7°,
   bbox scaled to footprint area), flat roof, 3 storey(s).
2. Openings: 14 front bays, 8 side bays per floor per evidence/photo rhythm.
3. Features/materials: documented features in sculpt.py stage-3 section; wall/roof/accent
   palette from evidence; lettering not modelled.

Heights eave 11.5 m / total 12.6 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix

5. Fix (stage-5, `rounds/stage-5.gltf` = candidate): front piers + stepped central parapet + documented stone retaining wall strengthened; brick darkened. Not-digitized/inferred bays + too-big footprint unchanged. Regression check vs stage-3: no added complexity without documented/judge-cited evidence; regular windows/silhouette unchanged except as noted. Re-judge pending (separate agent).

## Judge reviews

# Judge — 100007546 Seminole High School
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-5 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/2/2/2/2 = 2.0
Verdict: HELD
Largest discrepancy: NPS not digitized, bay rhythm inferred from summary; identity_held nearest 3108m2 footprint, Art Deco detail/flagpole/retaining wall barely read
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Three-story school slab with regular windows inferred, honestly flagged. Cannot pass on inferred evidence plus oversize footprint.
Regression/detail check: Windows regular grid inferred, flagpole present, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2/2/2/2/2 = 2.00
Verdict: HELD
Largest discrepancy: NPS not digitized, bay rhythm inferred from summary; identity_held nearest 3108m2 footprint, Art Deco detail/flagpole/retaining wall barely read
footprintProblem: too-big
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (front piers + stepped central parapet + documented stone retaining wall strengthened; brick darkened. Not-digitized/inferred bays + too-big footprint unchanged). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
