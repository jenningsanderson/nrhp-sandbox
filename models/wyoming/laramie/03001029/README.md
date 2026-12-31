---
nrhp_ref: 03001029
name: Wyoming Fuel Company
state: wyoming
county: Laramie
city: Cheyenne
address: 720 W. 18th St.
gers_id: 24552bfc-93df-482f-90a9-a21e9cb4e52c
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged-with-noncontributing
footprint_evidence: 'candidate 24552bfc v1 point-in-footprint (score 90) named Wyoming
  State Administration, 1566.1 m2, merged L: west slice 15.2x30.9 m = documented 53x105
  ft warehouse + east steel-building block (noncontributing, unmodelled); north motor-pool
  building is a separate footprint, also unmodelled'
lon: -104.8229308
lat: 41.1323803
eave_height_m: 8.2
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001029.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001029.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001029
sculpt: sculpt.py
anchor:
  lon: -104.8229308
  lat: 41.1323803
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 010300000001000000080000007dd4ba68a3345ac00736f80cf29044408ec3aa8ba5345ac0211d1ec2f890444042c81e46ad345ac0ad461becf2904440f486fbc8ad345ac018af1e9cf4904440582c8f7fb0345ac078616bb6f2904440ef810cd3ad345ac070bd5c7aea904440f09018f3a9345ac015527e52ed9044407dd4ba68a3345ac00736f80cf2904440
  bbox:
  - -104.8232726
  - 41.1321557
  - -104.8224737
  - 41.1325915
publishable: false
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001029 - Wyoming Fuel Company

Bespoke `sculpt.py` (no arguments; writes `rounds/stage-1..2.gltf` and `candidate.gltf` == `rounds/stage-3.gltf`, sha256-verified). NPS Text+Photos fetched paced (no 429) to shared Wyoming cache 2026-12-31; Section 7 read, photos viewed. Rendered `render.png` with `pipeline/manual/render_fit.py` and visually compared. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE untouched (coordinator's). Status **PENDING-JUDGE**, publishable false.

## Evidence (Section 7 read; photos viewed)
Two-story flat-roofed brick warehouse 1929+1937 north extension (identical exterior), documented 53x105 ft, low cement-capped parapet, cement-capped pilasters, paired six-light pivoted metal windows with cement lintels spanning pairs, west concrete loading platform + three freight bays (two brick-sealed, northernmost overhead door), east blind first story with lintels, boarded freight bay, shallow brick entrance addition with wood portico. Photos: SW/SE, SW, east entrance.
## Stages
1 Warehouse slice of merged footprint + parapet, platform, entrance addition/portico. 2 Seven paired bays both long sides, south end windows, freight bays, entrance. 3 Pilasters, spanning cement lintels, blind lintels, parapet cap, sealed-bay panels. Render SW viewed: pilaster bays, platform and freight bays read vs photos; brick texture carries colour.
## Gaps
East steel building and north motor-pool building (noncontributing) deliberately unmodelled; basement freight ramp abstracted. No Mapillary needed.

## Stage 5 fix (2026-12-31, judge HELD 2.9, footprintProblem too-big)
Addressed judge fix list: the two brick-sealed west freight bays no longer have any dark opening/transom geometry — flush brick panels with only a recessed outline seam; northernmost bay rebuilt as a light metal overhead door with horizontal panel seams; spanning cement lintel bands deepened/widened to photo weight on both long sides and over the south end; south-end windows shrunk to small paired six-light units. East steel block and north motor-pool building remain unmodelled; `too-big` flag stands until the merged footprint is split upstream. `candidate.gltf` == `rounds/stage-5.gltf` (sha256-verified, clean rerun); SW/west render viewed against nomination photos. Pending re-judge; JUDGE.md/index untouched.

## Judge reviews

# Judge review — 03001029 Wyoming Fuel Company

Independent stage-3 judge (did not sculpt this model), 2026-12-31.
Evidence re-read/seen by judge: NPS nomination Text Section 7 and Photos
(SW/SE, west elevation, east entrance), fetched paced (no 429, no
Overpass), plus `render.png` (SW view) and README/sculpt.py. Identity:
Wyoming Fuel Company warehouse, 720 W. 18th St., Cheyenne; GERS
`24552bfc-93df-482f-90a9-a21e9cb4e52c`. Candidate identity verified:
`candidate.gltf` == `rounds/stage-3.gltf`, sha256
`aca57489fc3cd7754c0bd8c2fc198d3bd2e02efa9d8b155e741abff6f055350b`.

footprintProblem: `too-big` — the single allowed value; the sculptor's
invented `merged-with-noncontributing` is mapped to it. The 1,566.1 m2
merged L polygon contains the documented 53x105 ft warehouse (west
slice, modelled) plus the noncontributing east steel-building block
(correctly unmodelled); the north motor-pool building is a separate
footprint, also unmodelled. The modelled slice is the right building
at the right size, but the footprint itself overstates the resource,
so footprint fit is demoted below the bar.

Scores: massing/roof 3.5, openings/bays 3.0, features 3.0,
materials/color 3.0, footprint fit 2.0 (mean 2.9)

What reads correctly: two-story flat-roofed brick warehouse slice at
documented proportions with low cement-capped parapet; seven pilaster
bays with paired windows and spanning cement lintels on the long
sides; west concrete loading platform; south-end windows; east blind
first story with lintels, boarded freight bay, and shallow entrance
addition with portico (per Section 7, off-render). Bay rhythm and
window regularity preserved; noncontributing blocks not invented.

**Largest discrepancy:** the three west freight bays all render as
dark openings with pale transoms, but Section 7 and the west-elevation
photo show two bays sealed over with brick (reading as brick panels)
and only the northernmost retaining a light metal overhead door. As
rendered, the sealed/open distinction — the west elevation's main
story — is lost/inverted. Secondary: the cement lintels in the photos
are broad pale bands spanning each bay and read much stronger than
the model's thin lintel strips, and the south-end windows render
larger/simpler than the small paired six-light units photographed.

Fixes for next round (stage 4/5, in priority order):
1. Make the two sealed west bays read as brick panels (wall material,
   no dark opening/transom) and the northernmost bay a light overhead
   door.
2. Deepen/widen the spanning cement lintel bands to photo weight.
3. Shrink south-end windows to paired six-light proportions; keep the
   east steel block and motor-pool building unmodelled and the
   `too-big` flag until the footprint is split upstream.

Verdict: **HELD-QUALITY (shipped, noted)** — pass bar mean ≥3.5, no
category <3, footprint fit ≥3; footprint fit 2.0 (`too-big`) and mean
2.9 miss the bar. Ship-everything: shipped with quality and footprint
problem noted, not held back.

## Independent stage-5 re-judge (2026-12-31, did not sculpt/fix)
Candidate verified `candidate.gltf` == `rounds/stage-5.gltf`, sha256 `51e86cffbad0570030c6b5bfeeb686c2b56322747f42d92fc68b49f3283735d1`. Render vs cached NPS photos/text re-checked.
Scores: massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.0, footprint fit 2.0 (mean 3.1). footprintProblem `too-big` stands.
Verdict: **HELD** (mean <3.5, footprint fit <3; shipped, noted).
Largest discrepancy: merged footprint still overstates resource (east steel block in polygon, correctly unmodelled); model-side, pilasters/brick variation remain faint and loading platform reads oversized/pale. Sealed-vs-open freight bays and lintel weight now correct.
Regression: none — regular paired windows/bay rhythm preserved, no over-complication.
