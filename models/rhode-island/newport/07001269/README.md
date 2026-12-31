---
nrhp_ref: 07001269
name: Murphy, Dennis J., House at Ogden Farm
state: rhode-island
county: Newport
city: Middletown
address: 641 Mitchell's Ln.
gers_id: 2f9a8ee4-3495-47d0-9e23-fa9967a2af6d
overture_version: 4
status: finished
publishable: true
held_reason: null
footprint_problem: none
lon: -71.2617411
lat: 41.5224257
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001269.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001269.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001269
sculpt: sculpt.py
anchor:
  lon: -71.2617411
  lat: 41.5224257
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ec4493d5bed051c03cc1feebdcc2444021ce1ec3bed051c03acf3351dfc244409e17dd30c0d051c017838769dfc24440219ad42bc0d051c0f3ee2312e0c24440b5c6a013c2d051c09f1edb32e0c24440315bb22ac2d051c0c4a40925ddc24440ec4493d5bed051c03cc1feebdcc24440
  bbox:
  - -71.261851
  - 41.522367
  - -71.2616432
  - 41.522467
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: b04b3bdb-e7d9-4237-a66d-e180ca5172ad
  judge_agent: e77d93d8-257a-44bc-a41c-351054b54efb
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001269 — Murphy, Dennis J., House at Ogden Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate). Stage-3 = candidate
(sha256 `cbe1e2e26bb06817d49911190b3621958d87b55fc0d0e8172571642140ce9917`), verified standalone from this folder
(`rm candidate.gltf && python3 sculpt.py`, exit 0, 2026-12-31) and by hash
equality with `rounds/stage-3.gltf`. Facade-facing renders checked against
nomination text/photos; blank walls and glazing fixed before finishing.
**Sculptor only — held, publishable false, awaiting independent judge; no
score or verdict claimed. No JUDGE.md (separate judge follows).**

## Evidence (nomination Section 7 read; photos viewed where digitized)

Vernacular Queen Anne, east-facing, two-by-four-bay wood frame, "2¼-storey" house with ell on west elevation, cross-gable asphalt roof, central brick chimney plus ell-end chimney, east facade end gable, porch spanning width under hip roof with turned posts and spool-work screens/brackets, clapboard first floor and decorative shingle above flared at second floor, two-storey flat-roofed tripartite bay on south elevation, oriel on north, 2/1 sash. Garage north is a separate outbuilding, not modelled. Photos PDF is the not-digitized placeholder; evidence is Section 7 text only.

## Match decision

Top candidate 2f9a8ee4-3495-47d0-9e23-fa9967a2af6d, Overture v4, score 90.0, dist 0.0 m, point-in-footprint, area 156.9 m². Confident; footprint east block plus west ell matches documented plan.
Anchor = footprint ring vertex-mean (-71.2617411, 41.5224257), never the NRHP point.

## Sculpt notes

East-west main block with cross-gable roof and east end gable, west ell, full-width east hip-roof porch on turned posts with brackets/rail/steps, south two-storey tripartite bay, north oriel, two chimneys, clapboard/shingle colour distinction with flared band, dark 2/1 windows. Heights: eave 6.6 m, ridge 10.2 m.
Explicit documented `baseColorFactor` on every material (wall/roof/accent/
trim) verified in the glTF; long walls/roofs/gables panelized (~0.6–1.8 m);
opening planes proud of walls; subdivided glazing as coherent dark grids;
signature features at documented scale. Unseen elevations follow the
documented rhythm; fine ornament is bands/blocks. Held, publishable false.

## Judge reviews

# Judge review — 07001269 Murphy House at Ogden Farm (Newport tranche N1, independent judge, stage-3)

Independent depth-2 judge; did not sculpt this model. Candidate hash verified
equal to rounds/stage-3.gltf (md5 match) before judging. Own facade-facing
z-buffer renders at az 0/90/180/270 in cache-newport-1/judge-renders/judge-07001269.png,
checked against README, nomination Section 7 text and digitized photos where present.

## Final scores
- massing: 4.0
- openings: 4.0
- features: 4.0
- materials: 3.5
- footprint: 4.5
- mean: 4.00

## Verdict
pass

## Largest discrepancy
Clapboard/shingle distinction only a flared band line; uniform tan walls unverified (text-only evidence).

## footprintProblem
none

## Identity
Confident: score 90, point-in-footprint, east block + west ell matches documented plan. Garage unmodelled. Photos PDF not digitized — Section 7 text only, colours therefore inferred.

## Justification
Queen Anne cross-gable with east end gable, full-width east hip porch on posts, south 2-storey tripartite bay, north oriel, two chimneys, 2/1 sash all present in az0/90/180/270 renders. No blank walls/shards. Porch spool-work/brackets minimal.

## Fix list
- Differentiate shingle upper vs clapboard lower in colour/texture
- Strengthen porch brackets/spool-work and oriel stained-glass cue
