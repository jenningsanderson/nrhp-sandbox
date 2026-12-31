---
nrhp_ref: 73000176
name: Claremont City Hall
state: new-hampshire
county: sullivan
city: Claremont
address: Tremont Sq.
gers_id: ee4629c9-7664-496a-ae69-3ee855437cbd
overture_version: 4
status: held
lon: -72.33696985
lat: 43.372606083
eave_height_m: 11.0
total_height_m: 27.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000176.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000176.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000176
sculpt: sculpt.py
anchor:
  lon: -72.33696985
  lat: 43.372606083
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000008b8ba372931552c058f844e8b1af4540ea93dc61931552c07d224f92aeaf45409059ac97951552c0d6f78667aeaf454019f89b9a951552c07bf3c06ca7af4540ac74779d8d1552c00f3dced9a7af45400bc2cbc28d1552c0e9c4d44cadaf4540aceddc6a8c1552c01e7c725eadaf45402f87dd778c1552c057827b54b2af454010374cd98e1552c02e31e076b2af4540520fd1e88e1552c0a89c4022b7af45400f030242901552c090543ab3b8af45403890e4a8921552c0a79608afb8af454062e17f86921552c0f695ac2fb7af4540d33da18d921552c050e7e50bb5af45403fb21424911552c0f2fe89dbb2af45405d137761901552c02dbb16e3b2af45405de2c803911552c0e6b22cf3b1af4540aff490df911552c0bd337ff1b1af45408b8ba372931552c058f844e8b1af4540
  bbox:
  - -72.3372561
  - 43.3722969
  - -72.3366954
  - 43.3728241
publishable: false
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; held (sullivan-0): identity confident (named Claremont City
  Hall, point-in-footprint); merged 1678m2 complex inflates siting, 25m main block
  + 12x26m north wing not footprint-true, footprint fit 2 (JUDGE)'
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; held (sullivan-0): identity confident (named Claremont
    City Hall, point-in-footprint); merged 1678m2 complex inflates siting, 25m main
    block + 12x26m north wing not footprint-true, footprint fit 2 (JUDGE)'
  sculptor_agent: e2686e57-32b9-41d4-82fd-975bd65b3f4f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000176 — Claremont City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence
Brick rectangular two-storey (photo three levels incl rusticated ground) city hall/opera house, square clock tower off-center on south side, low hip roof, assembly hall 65x63x16ft. Photo: south front, rusticated stone ground floor, arched windows upper floors, central pedimented entrance below tower, sculptural crest above entry, clock stage with arched belfry openings below, small cupola/chimney right.

## Match decision
confident point-in-footprint score107.3 name 'Claremont City Hall;Claremont Police' 1678.5m2 merged complex (south main block + north wing in outline); Community Dental 732m2 rejected by name. Chosen GERS `ee4629c9-7664-496a-ae69-3ee855437cbd` v4, score 107.3, dist 0.0 m, area 1678.5 m2, sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.33696985, 43.372606083), never the NRHP point (-72.33692762399994, 43.372486593000076).

## Model / stages / heights
1. Massing: footprint-rooted block(s)/roof/tower per evidence (frame u at 0 deg).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tower caps as documented; lettering not modelled.
Heights eave 11.0 m / total 27.0 m from nomination form and photo proportion. Unseen elevations follow documented rhythm. Mapillary not used.
5. Fix (stage-5, judge HELD 2.60): south front rescaled 43→25m (82ft plot frontage) inside merged complex outline, main block 25x20m with narrower/lower north wing behind; tower clock stage now clock discs on three faces with paired belfry arches below; arched bay rhythm kept regular.
6. Fix (stage-6, re-judge HELD 2.80): tower narrowed 8→5 m and offset off-centre (centre u=2.5, entry/portico/crest shifted below it), clock panel behind disc; north wing narrowed/lowered (12 m wide, 7.5 m eave) and given regular arched openings on both sides and rear instead of blank walls. Merged-complex footprint remains held.

## Judge reviews

# Judge review — 73000176 Claremont City Hall
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Rescale the south front: modelled 43 m wide against an 82 ft (25 m) plot frontage; the merged complex outline has inflated the main block.
footprintProblem: merged

Clock tower off-center south, low hip roof, rusticated ground band, arched upper windows, pedimented entry and crest box are the right ingredients.
Massing scale is wrong: main block plus north wing fills the 1678 m2 merged outline, so the opera-house block reads far wider/lower than the photo.
Tower clock stage is an arched window, not a clock face; belfry openings below it are missing.
Brownstone/brick palette is plausible; footprint fit fails on merged-complex inflation.

## Re-judge after stage 5
Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Tower is too wide and near-centered vs photo's narrower off-center tower, and the blank north wing still inflates the merged complex.
footprintProblem: merged
South front rescaled to 25 m, clock discs on three faces and paired belfry arches below replace the arched-window clock stage; arched bay rhythm regular.
Clock discs render as small triangular artifacts and crest/entry remain simplified; north wing has no openings.
Improvement from prior mean 2.60, still HELD on merged footprint.

## Re-judge after stage 6
Re-judge scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged 1678 m2 complex still inflates siting — 25 m main block plus 12x26 m north wing is not footprint-true, and crest/clock remain simplified discs/boxes.
footprintProblem: merged
Tower narrowed to 5 m and offset off-centre with entry below it, clock panel behind disc, and north wing narrowed/lowered with regular arched openings instead of blank walls; candidate verified identical to rounds/stage-6.gltf.
Regression check vs stage 3: 43 m frontage error is corrected and arched rhythm stays regular; added wing openings are regular, not complexity without evidence, though wing form is inferred.
Improvement from stage-5 mean 2.80 to 3.00, still HELD on merged footprint fit.
