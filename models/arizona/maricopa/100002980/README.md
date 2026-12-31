---
nrhp_ref: '100002980'
name: Stout's Hotel
state: arizona
county: maricopa
city: Gila Bend
address: 133 E Pima St.
gers_id: d5b5b7c9-8977-4408-9486-124b90a4b8a5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.71606717
lat: 32.9472253
eave_height_m: 7.0
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002980.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002980.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002980
sculpt: sculpt.py
anchor:
  lon: -112.71606717
  lat: 32.9472253
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e51714bcd72d5cc0cc649357427940406f8e290ed62d5cc074644051347940402fd91df7d22d5cc0565f025c357940403ae05fa9d32d5cc08e79782a3b7940405f35e03dd12d5cc0be1182fa3b794040dd56c4fad02d5cc0526ffc3f3d7940400db0ea07d02d5cc0e08508933d794040832568ddd02d5cc03052de7d44794040876066e9d42d5cc001028c1d43794040cf0fc8cad42d5cc0afc1b11d42794040aad788bbd52d5cc0492a53cc41794040aa059bdfd52d5cc06d14a3f842794040e51714bcd72d5cc0cc64935742794040
  bbox:
  - -112.7162924
  - 32.9469091
  - -112.7158222
  - 32.9474027
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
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

# 100002980 — Stout's Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

Stout's Hotel two-story flat-roofed stucco/adobe, 74x77 ft body, one-story open concrete porch/veranda street sides, second-floor balcony porch, French doors to balcony, mission tile parapet top, dark golden buff walls. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `d5b5b7c9-8977-4408-9486-124b90a4b8a5` v4, score 36.5, dist 3.5 m,
area 1425 m², Overture height 4.985935688018799, name None.
identity_held merged half-block footprint 1425m2; block shrunk to documented 74x77ft hotel body offset within footprint, ruin/mercantile site not modelled
Anchor = footprint ring vertex-mean (-112.71606717, 32.94722530), never the NRHP point [-112.71586999999994, 32.94712000000004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.6×23.5 m frame at 11.4°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.78, 0.62, 0.38, 1] texture stucco; roof [0.6, 0.3, 0.2, 1]. Eave 7.0 m / total 7.6 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: flat roof inset behind mission-tile parapet, veranda/balcony attached on two street faces, paired French doors to balcony, small bathroom windows, light-court parapet inset (merged-footprint cap unchanged). Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 100002980 Stout's Hotel

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: merged half-block footprint shrunk to hotel body caps footprint; porch/balcony frames are offset from walls under a pale flat roof slab
footprintProblem: merged

Evidence: two-storey flat-roof stucco/adobe 74x77ft, one-storey open concrete porch/veranda on two street sides, second-floor balcony porch, paired French doors to balcony, small bathroom windows, mission tile parapet top, dark golden buff walls, U-shaped second floor/light court. Renders: flat block with pale trim roof slab and thin red parapet line, porch/balcony colonnade detached on one side and grey boxes on another, regular bowtie windows both floors instead of French doors. Buff palette in README but renderer ignores stucco TEXTURE so walls pale; roof material only parapet band.

Regression/detail: candidate == stage-3. Merged 1425m2 footprint, shrunk body, cap + footprintProblem merged. Bbox openings/bowties, porch offset, pale flat roof, light court/French-door rhythm absent.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 3/4/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: merged half-block footprint (1425 m2) caps footprint; documented hotel body is shrunk within it
footprintProblem: merged

Flat roof inset behind mission-tile parapet, veranda/balcony attached on two street faces with columns and rail, paired French doors to the balcony, small bathroom windows on plain faces, light-court parapet inset. Dark golden buff palette reads, stucco texture ignored. Regression vs stage-3: offset porch/balcony, bowties and pale slab fixed, no evidenced feature deleted; merged cap unchanged. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 not met.
