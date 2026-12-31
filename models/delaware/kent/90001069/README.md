---
nrhp_ref: '90001069'
name: Coursey, Thomas B., House
state: delaware
county: kent
city: Felton
address: Co. Rd. 388 N of Coursey Pond
gers_id: 80ec815f-2adf-481b-adb2-5a13ef4f5c8f
overture_version: 4
status: finished
lon: -75.51122146
lat: 38.99103678
eave_height_m: 9.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001069.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001069.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001069
anchor:
  lon: -75.51122146
  lat: 38.99103678
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003c81559ab9e052c07e463360da7e4340d8b04bf9b5e052c0d3da34b6d77e43404a10093ab5e052c0de205a2bda7e4340ade012dbb8e052c0898c58d5dc7e43403c81559ab9e052c07e463360da7e4340
  bbox:
  - -75.5113283
  - 38.990958
  - -75.5110612
  - 38.9911143
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001069 — Coursey, Thomas B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Evidence: NPS Text Sec.7 + Photos pp.1,3 viewed. 1867 three-story five-bay low hip-roofed center-hall single-pile rectangular frame house, Italianate brackets/box cornice, original two-story shed-roofed south wing, recent one-story east/rear kitchen wing (not in footprint, not modelled), Gothic-detailed hip-roofed front porch with drop pendants/jigsawn brackets/balustrade, interior brick chimneys at north/south main endwalls and south wing, 2/2 sash all floors with moulded surrounds, panelled/louvered shutters, weatherboard on brick foundation. MATCH: top candidate dist 3.7m, 19.7x10.8m rectangle = main block (u-8.5..5.5) + south wing (u5.5..12.7), facade v-3.7. Main/wing split inferred from five bays + Photos. Anchor unverified.
Frame u at -26 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above.

Identity confidence: confident - top candidate 3.7m, isolated rural house, rectangle decomposes main+south wing. Chosen GERS 80ec815f-2adf-481b-adb2-5a13ef4f5c8f v4,
score 36.3, dist 3.7 m, area 194.5 m2,
Overture height 5.759493827819824, sources ['Microsoft ML Buildings'], name None,
evidence ['dist 3.7m']. NRHP point [-75.51127629799998, 38.99098331300007] (never the anchor).
Anchor = footprint ring vertex-mean (-75.51122146, 38.99103678), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (weatherboard), trim bands,
   cornices/chimneys/dormers/tower detail as documented; lettering not modelled.

Heights: eave 9.0 m, total 11.0 m. Main eave 9.0/hip ridge 10.6m (three story, Photos), south wing eave 6.2 shed to 7.0m, chimneys 11.0m; Overture height 5.76m below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.
Render-checked with `pipeline/render_gltf_png.py` against the nomination
photos; the isometric renderer ignores wall texture and shards some
arched/lancet openings.

## Uncertainties

Anchor unverified. See MATCH note in Evidence for footprint decomposition /
reassignment / merged-complex flags where applicable.

## Judge reviews

# Judge KJ14 — 90001069

Final scores: 3.5/3.0/3.5/4.0/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Ground-floor centre-bay window overlaps the front door, and rear main elevation omits third-floor windows shown in the northeast photo.
footprintProblem: merged

Identity: confident — isolated house 3.7 m from NRHP point, rectangle decomposes into 3-story main block plus 2-story south wing matching west facade photos; recent 1-story east kitchen wing excluded. Massing/roof 3.5: three-story five-bay low-hip main block and shed-roofed south wing correct, hip reads heavy/pyramidal in render. Openings/bays 3.0: five bays over three floors with dark shutters and wing/end windows correct, but centre ground window/door overlap and rear third floor missing. Features 3.5: Gothic porch with columns, rail, brackets/pendants and steps, Italianate cornice/brackets and three chimneys present, porch detail generic versus elaborate jigsawn work. Materials/color 4.0: pale weatherboard, dark shutters/roof and brick foundation palette correct. Footprint fit 3.5: merged main+wing rectangle rooted well, split inferred from bays/photos. Independent judge KJ14, did not sculpt; rendered candidate.gltf and compared with cache-K11 nomination text/photos.
