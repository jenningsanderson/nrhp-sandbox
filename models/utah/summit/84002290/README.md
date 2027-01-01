---
nrhp_ref: 84002290
name: Holman, Samuel, House
state: utah
county: summit
city: Park City
address: 307 Norfolk St.
gers_id: 50ecb985-b7e6-4edd-b336-7be9e8f1d296
overture_version: 3
status: held
held_reason: held pending review
identity_held: false
lon: -111.49725027
lat: 40.6415238
eave_height_m: 3.9
total_height_m: 7.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002290.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002290.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002290
anchor:
  lon: -111.49725027
  lat: 40.6415238
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bd1aa034d4df5bc022043f051b524440895869f7d0df5bc0f1a77cbe1c524440d01b38b1d1df5bc0ea961de21f5244403a7e03eed4df5bc01af3df281e524440bd1aa034d4df5bc022043f051b524440
  bbox:
  - -111.4973712
  - 40.6414496
  - -111.4971293
  - 40.641598
publishable: false
footprint_problem: too-big
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: a0615442-0b4f-49cc-9e2f-183399232360
  judge_agent: d2d0839a-4f2b-4b65-8110-885de3de2824
  fix_agent: 647aa8e9-ecf1-47be-89c3-749f39b7eb6a
  rejudge_agent: f235e53b-e832-4e20-97fe-14777d31ccf9
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Holman, Samuel, House (84002290)

## Evidence
1-story frame pyramid house c.1900, truncated pyramid roof, archetypal type: symmetrical facade door slightly off-centre between two windows, low-pitch hip porch spanning facade, hip hood over entrance, north side porch with door+window, shed extension at northwest corner (side, as rear abuts hillside) (Section 7 + photo: metal pyramid roof).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: score 90.0, point-in-footprint, 198.5 m2, margin 63.9; trace oversize/merged with side extension, documented house modelled within it, trace not filled.
Chosen footprint: GERS 50ecb985-b7e6-4edd-b336-7be9e8f1d296 (Overture 2026-12-16.0, version
3), area 198.5 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.49725027, 40.64152380),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.9 m, total
7.45 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Tightened pyramid block/shed within oversize/merged 198.5 m2 trace (not filled); broad facade windows, hip entrance hood, north side-porch door, headers, corner boards, water-table.
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Holman, Samuel, House (84002290)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: 198.5 m2 trace is oversize/merged for the archetypal pyramid house; model sprawls with fragmented side-porch roofs and sparse narrow openings
footprintProblem: too-big
Regression check: Pyramid silhouette present at full scale; facade rhythm symmetrical in intent; porches open (thin roof panels shard in painter render, posts grounded); nothing floating; no flat roof
Justification: Type is right and point-in, but footprint fit below 3 and weak openings/features hold it.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: 198.5 m2 trace oversize/merged for archetypal pyramid house; model within it, footprint fit below bar
footprintProblem: too-big
Regression check: Block tightened, broad windows/entrance hood/north side-porch door added vs stage 3; no regression
Justification: Truncated pyramid roof, symmetrical facade and side porch read; held only on footprint.
