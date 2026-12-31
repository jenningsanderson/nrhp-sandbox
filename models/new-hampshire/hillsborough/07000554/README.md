---
nrhp_ref: 1835372
name: Bedford Presbyterian Church
state: new-hampshire
county: hillsborough
city: Bedford
address: 4 Church Rd.
gers_id: 5976ab42-63d5-4d93-9e5e-1560ff127bcf
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -71.5199609625
lat: 42.945331270000004
eave_height_m: 7.0
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000554.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000554.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000554
sculpt: sculpt.py
anchor:
  lon: -71.5199609625
  lat: 42.945331270000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000029000000de488f954ee151c0bf58294eff7845407ffb3a704ee151c00f22beb8f978454062307f854ce151c03fd46cd4f9784540af29eb924ce151c050954ad3fb784540bb4d6eca4be151c0de4f32defb784540cd8a4dd04be151c06d1e87c1fc784540c3ff0c2549e151c02b8b1de8fc7845409997683549e151c0c58b2a68ff784540eddd7aa848e151c00048b76fff784540706072a348e151c007674bb1fe784540b76e940648e151c0d7e2aeb9fe7845400551f70148e151c02bfbae08fe7845403bc9b15046e151c007af0221fe78454083a6255646e151c0e348b1edfe78454071b1fdbf45e151c0b3c414f6fe7845408f0fc4c345e151c089fdaf84ff784540ad591def44e151c0ad776e90ff7845406077baf344e151c0d6dc7646007945404eb0a48144e151c07dd92c4d0079454001ce418644e151c0ff417ffc00794540b4d771b243e151c023bc3d08017945403d7661b543e151c04dc5217601794540b68df5c33ee151c023a298bc017945405d8aabca3ee151c076e272bc0279454034f790f03de151c02e1c08c902794540f24c1e053ee151c08613e2db05794540b0b618f23ee151c0391a76ce0579454098744af63ee151c0748e4b660679454060eae74d45e151c0803c050a0679454089528c3d45e151c00ab6b69503794540ee5c18e945e151c010bba58b03794540a17ab5ed45e151c03f259d37047945405891d10149e151c06f7b270b0479454010b45dfc48e151c040e31d3b03794540c2f9d4b14ae151c0cf6ff32103794540b0bcf5ab4ae151c058e36c3a0279454021729fc14be151c04cab7c2a02794540e5b512ba4be151c0fa3c900601794540fd0b4e8e4ce151c0d6c2d1fa0079454038b1d1834ce151c0188a856bff784540de488f954ee151c0bf58294eff784540
  bbox:
  - -71.5204214
  - 42.9451209
  - -71.5194055
  - 42.9455078
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000554 — Bedford Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

NPS Text+Photos: 1832 Federal/1894 Colonial Revival, 51x71ft single-story clapboard church facing east, deep Ionic portico (6 columns), pediment fanlight, 3-stage square tower (clock base, open belfry, octagonal drum, gold cushion roof, weathervane), N/S sides 3 bays paired 6/6 with semicircular fans, granite foundation; 1998 fellowship hall west linking 1870 vestry/parish house SW. Photos 1-3 viewed.

## Match decision

confident merged-complex: score75.4 dist14.6 area1411.8; footprint is whole complex, church is east lobe (local x23-45,y2-18), fellowship/parish modelled low west/SW. Anchor = footprint ring vertex-mean (-71.5199609625, 42.945331270000004), never the NRHP point [-71.51945978999998, 42.94523342100007].
Primary GERS `5976ab42-63d5-4d93-9e5e-1560ff127bcf` v5, score 75.4, dist 14.6 m, area 1411.8 m².

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s)/tower/roof form per evidence (u at 0°).
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/spire detail as documented; lettering not modelled.

Heights eave 7.0 m / total 19.0 m from story count and photo proportion.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.
5. Stage-5 fix (judge HELD 2.60): fellowship hall constrained to the merged footprint lobe abutting the church, west link and connector added so the parish house (now inside the SW lobe) is connected, no floating block; paired 6/6 sash with semicircular fans replace single wide arches; gold cushion roof in pale trim. Regression/detail check: render viewed, connected chain within footprint, church portico/tower unchanged. Awaiting re-judge.

## Judge reviews

# Judge review — 07000554 Bedford Presbyterian Church
Judge agent: separate judge
Final scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Constrain fellowship/parish blocks to the merged footprint and connect them to the church; parish block currently floats disconnected southwest.
footprintProblem: merged
Church east lobe with portico and three-stage tower is recognizable, but fellowship hall is an oversized plain block and parish house is separated by a gap, so complex massing fails against photos.
Three side bays and front door/windows present, but paired 6/6 sash with semicircular fans are single wide arches; fellowship/parish openings generic.
Six-column Ionic portico, pediment fanlight disc, clock discs, open belfry and octagonal drum present; gold cushion roof modeled dark and weathervane minimal.
White clapboard and dark roof correct for church; gold tower roof color missing.
Footprint is the whole merged complex (1411.8 m2); model blocks overshoot/disconnect within it, footprintProblem merged.

## Re-judge after stage 5
Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Fellowship/parish blocks are now connected but remain oversized plain gabled masses dwarfing the church; articulate them to the merged-footprint lobes and photo proportions.
footprintProblem: merged
Improvement vs prior 2.60: parish house no longer floats disconnected southwest — west link/connector chain sits inside the merged footprint, paired 6/6 sash with semicircular fans replace single wide arches, cushion roof now pale instead of dark.
Regression check vs stage 3: church portico, clock discs, open belfry and octagonal drum unchanged; gold roof reads pale trim, not gold, and weathervane remains minimal.
Held below 3.5 on complex massing within the 1411.8 m2 merged footprint.
