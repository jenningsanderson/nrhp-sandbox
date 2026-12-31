---
nrhp_ref: '97001118'
name: Ross, Edgar and Rachel, House
state: delaware
county: sussex
city: Seaford
address: 413 High St.
gers_id: 48c94c82-2867-48f2-9005-b1af1b768e8a
overture_version: 4
status: held
lon: -75.60972256
lat: 38.64356354
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001118.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001118.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001118
anchor:
  lon: -75.60972256
  lat: 38.64356354
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000056197c5006e752c0a6400bae5e524340c248d4b004e752c0057756c15e524340571fb4c304e752c0983e2ab462524340ebef5b6306e752c0cec7b5a16252434056197c5006e752c0a6400bae5e524340
  bbox:
  - -75.6097649
  - 38.6435144
  - -75.6096613
  - 38.6436372
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2e1bea4b-3f0f-43ef-8757-472be3629216
  judge_agent: cd9aa44a-f7da-46f0-830a-2b9b51e9172a
  fix_agent: b7f57bf3-b2af-4284-9dcc-1c9da3cb1f75
  rejudge_agent: 246af7cb-60d0-4056-816f-718d7146d3fc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001118 — Ross, Edgar and Rachel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Edgar and Rachel Ross House (413 High St., Seaford), c.1894-97. Evidence: NPS Text Sec.7 + Photos 1-8 viewed (exterior 1-3). Two-and-one-half-story brick foursquare, hipped roof with dormers on all elevations (north two-window hipped dormer, others one-window shed), one-story north+west porch with classical columns and shallow sawtooth arches, SE two-story brick ell, SW two-story clapboard ell, segmental-arch 2/1 sash, denticulated cornice, open eaves with ogee rafter ends, two parged corbeled chimneys. MATCH: top candidate point-in-footprint score 90, area 114.5 m2; rectangle read as main block + porch strips + rear ells. East one-story brick office addition lies outside this footprint and is not modelled. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above.

Identity confidence: confident — point-in-footprint; rectangle size fits main block + porch + rear ells. Chosen GERS 48c94c82-2867-48f2-9005-b1af1b768e8a v4,
score 90.0, dist 0.0 m, area 114.5 m2,
Overture height 4.120187759399414, sources ['Microsoft ML Buildings'], name None,
evidence ['point-in-footprint', 'dist 0.0m']. NRHP point [-75.60968809499997, 38.643561023000075] (never the anchor).
Anchor = footprint ring vertex-mean (-75.60972256, 38.64356354), unverified.
No Mapillary used.

## Model / stages / heights

2.5-story brick foursquare with steep hipped roof, north two-window hipped dormer plus shed dormers, wrap north/west porch, SE brick ell, SW clapboard ell, segmental-arch sash, parged chimneys.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/dormers/tower detail as documented; lettering not modelled.

Heights: eave 6.2 m, total 9.4 m (see sculpt.py height note).
Render-checked with `pipeline/render_gltf_png.py` against the nomination
photos; the isometric renderer ignores wall texture and shards some
arched/lancet openings.

## Uncertainties

East one-story brick office addition is outside the chosen footprint and not modelled; ell split and porch infill inferred; shed dormers rendered as small gable dormers.

## Stage 5 fix (2026-12-30)
Judge's largest discrepancy addressed: main foursquare enlarged to 7.2x7.0 m and ells lowered/shortened (eave 5.0 m, ridge 6.2 m) so the main block dominates; flat porch slabs replaced with hipped north/west porch roofs wrapping the corner; side/rear dormers rebuilt as documented one-window shed dormers; both parged chimneys moved onto the main roof. East office addition still outside footprint, unmodelled. Render-checked (pipeline/render_gltf_png.py): main block dominant, shed dormers and hipped porch read correctly; renderer shards some arched openings as before.

## Judge reviews

Final scores: 3.0/3.5/3.5/3.5/3.0 = 3.3
Verdict: HELD
Largest discrepancy: Main foursquare block is undersized against the ells and flat-slab porch roofs replace the documented hipped porch roof.
footprintProblem: too-small

Scores are massing/openings/features/materials/footprint. Separate critical judge; did not sculpt. Compared README+sculpt.py, fresh render, Text Sec.7 and exterior Photos 1-3 (cache-S2F).
Justification: Brick 2.5-story foursquare with steep hipped roof, north two-window hipped dormer, wrap north/west porch on classical columns, SE brick and SW clapboard ells, segmental-arch sash and parged chimneys are all present and recognisable. Deductions: main block (6.7x5.9 m) is too small relative to the two-story ells and porch strips carved from the rectangle, porch roofs are flat slabs not hipped with sawtooth arches, side/rear dormers are gable-form not shed, chimneys sit on the ell roof, and the east one-story brick office addition lies outside the footprint and is omitted. Brick/clapboard palette in sculpt.py is apt; renderer ignores wall texture.
Identity: confident — point-in-footprint (score 90) at 413 High St and rectangle size fits main block+porch+ells; footprint is too small for the whole property, not a wrong building.

## Re-judge stage-5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.0 = 3.4
Verdict: HELD
Largest discrepancy: East one-story brick office addition remains omitted outside the too-small footprint, and rear ells still rival the main block in render.
footprintProblem: too-small
Justification: Stage-5 fix verified in fresh render (candidate=stage-5): main foursquare enlarged/dominant, ells lowered, hipped north/west porch roofs wrap corner replacing flat slabs, side/rear dormers now shed-form, both chimneys on main roof; no regression in brick/clapboard palette or segmental-arch sash rhythm. Remaining: sawtooth porch arches/denticulation/ogee rafter ends only banded, chimneys oversized pale blocks, dormers boxy, east office addition unmodelled. Mean 3.4 below 3.5 pass bar.
Identity: confident — point-in-footprint score 90 at 413 High St; footprint too small for whole property, not wrong building.
