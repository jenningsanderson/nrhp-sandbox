---
nrhp_ref: 78002663
name: Whitmore, George Carter, Mansion
state: utah
county: juab
city: Nephi
address: 106 S. Main
gers_id: 9a33b069-cb20-42e2-b461-eafbea613721
overture_version: 1
status: held
lon: -111.83655675
lat: 39.708153575
eave_height_m: 7.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002663.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002663.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002663
anchor:
  lon: -111.83655675
  lat: 39.708153575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c10e52a687f55bc0a1db4b1aa3da4340202e94a787f55bc0b76dce77a6da4340ff3053a48cf55bc03af0c572a6da4340a01111a38cf55bc0b81d1a16a3da4340c10e52a687f55bc0a1db4b1aa3da4340
  bbox:
  - -111.8367091
  - 39.708102
  - -111.8364044
  - 39.7082052
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 78002663 — Whitmore, George Carter, Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Eastlake/Queen Anne mansion, 3 stories incl basement+full attic, tan brick, red sandstone foundation/window surrounds, asymmetrical, domed turret with tin finial, tin finials on gable + side porch, rounded side porch with round posts/bracketed cornice, front porch with rounded posts/projecting carved pediment, north side porch, spindle baluster balcony over front porch, leaded/curved glass. Photos pp.1-4 viewed: steep cross-gable/hip roof, corner turret dome, wrap porches. Front faces west (Main St).

## Match decision

Top candidate point-in score 90, 295.8 m2 26.1x11.4 m. Confident.
Anchor = footprint ring vertex-mean (-111.83655675, 39.708153575), never the NRHP
point [-111.83658125899996, 39.708196067000074]. Footprint 295.8 m2, dist 0.0 m,
score 90.0, sources ['OpenStreetMap'], name None.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 7.2 m, total 11.4 m. Eave 7.2/ridge 10.2, turret finial 11.4 m from photos; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: steep cross-gables/full attic rebuilt over hip slab, tall domed turret with finial at corner enlarged, front+rounded side+north porches with round posts/pediment/balcony enlarged, red sandstone trim/foundation, denser windows, tan brick. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 78002663 (juab)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 2/5
- Openings/bays: 2/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 2/2/3/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Steep cross-gable/attic mansion is flattened into a long hip slab; domed turret and wrap porches are undersized.
footprintProblem: none

Fix instructions: Rebuild steep cross-gables/full attic, tall domed turret with finial at corner, front+rounded side+north porches with round posts/pediment/balcony, red sandstone trim on tan brick, denser windows.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Steep cross-gables improved, but domed turret and wrap porches remain undersized/token and tan brick/red sandstone trim read beige with only a red base band.
footprintProblem: none
Regression check: Improved vs stage-3 (hip slab replaced by cross-gables, denser windows); no opening irregularity; finial retained as finial, not spire.
