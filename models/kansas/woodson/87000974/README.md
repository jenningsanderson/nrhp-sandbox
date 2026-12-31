---
nrhp_ref: '87000974'
name: Yates Center Carnegie Library
state: kansas
county: woodson
city: Yates Center
address: 218 N. Main
gers_id: e6e3ad1e-dfdd-44e9-80c4-26bb0a965b32
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; assumptive score9 dist31
lon: -95.73216070000001
lat: 37.883163100000004
eave_height_m: 5.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000974.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000974.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000974
sculpt: sculpt.py
anchor:
  lon: -95.73216070000001
  lat: 37.883163100000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ba47db9ddaee57c0707033260ef14240f4e38ae6dcee57c0e7ba3a110ef1424095ad3fd3dcee57c04318e4d308f142405b11908adaee57c0cccddce808f14240ba47db9ddaee57c0707033260ef14240
  bbox:
  - -95.7322327
  - 37.8830819
  - -95.7320887
  - 37.8832443
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; assumptive score9 dist31
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000974 — Yates Center Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix applied, awaiting independent re-judge. Stage-3 judge scores 3/4/3/4/2 = 3.2 HELD, footprintProblem: too-big (see JUDGE.md).

## Evidence (Section 7 read; Photos PDF viewed)

c.1912 one-story red-brick Eclectic library, west facade, corner lot one block north of courthouse square, ~52ft NS x32ft EW, raised foundation limestone water table/base, ridge hipped roof, 3-bay facade/rear 1 bay deep, five-sided projecting entry pavilion recessed door, oversized limestone voussoir arch, 'Library' tablet (lettering not modelled), dentilled limestone entablature curved pediment, dormers/pantiles removed 1930s (not modelled), flanking facade groups of four 4/2 windows 2/2 transoms limestone separators/sills/lintels recessed brick panels, foundation 3/1 windows; N/E/S groups of three (2 groupings N+S, 3 E), brick chimneys rear+north. Photo west/south viewed.

## Match decision

IDENTITY_HELD assumptive: nearest candidate e6e3ad1e score 9.0 dist 31.0m (next 134m), area 218m2 height 4.76, footprint 12.7EWx18.0NS vs stated 32x52ft (9.8x15.8m) plus west pavilion - ML footprint inflated ~15% per dimension, orientation/facade-west/height/one-block-north-of-square converge, no footprint at NRHP point. Below score>=34 / <=25m bar; sculpted flagged identity_held for judge/coordinator verification, not confident.
Anchor = footprint ring vertex-mean (-95.73216070000001, 37.883163100000004), never the NRHP point
(-95.73201279799997, 37.88351595600005). Candidate score 9.0, dist 31.0 m,
area 218.0 m², sources Microsoft ML Buildings.

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.7×18.0 m block on footprint axes
   (u=EW, v=NS, angle 0°), roof/tower/pavilion massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, sign/tablet bands
   as documented; lettering not modelled.

5. Stage-5 fix (judge largest discrepancy): model shrunk to stated 32x52 ft (9.8x15.8 m) centred on anchor instead of inflated ML footprint, five-sided pavilion, recessed door under oversized voussoir arch, curved-pediment approximation, slimmed chimneys; identity remains HELD (31 m assumptive match, unverified). Regression check vs stage 3: window regularity/bay rhythm preserved, no complexity added without evidence; verified no-arg run writes candidate.gltf and render checked.

Heights eave 5.4 m / total 8.0 m from nomination form and
photo proportion (see sculpt.py docstring). Wall [0.58, 0.29, 0.21, 1], roof [0.34, 0.32, 0.3, 1],
texture brick. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Independent judge — 87000974 Yates Center Carnegie Library

Scores: 3/4/3/4/2 = 3.2
Verdict: HELD
Largest discrepancy: Footprint is an unverified assumptive match 31 m from the NRHP point, inflated about 15% per dimension versus the stated 32x52 ft (12.7x18.0 m modelled), so the whole model is oversized and its identity is unconfirmed.
footprintProblem: too-big

Evidence: Section 7 (c.1912, one-story red brick, 52 ft NS x 32 ft EW, raised foundation with limestone water table/base, ridge hipped roof, 3-bay west facade, five-sided projecting entry pavilion with recessed door, oversized limestone voussoir arch, 'Library' tablet, dentilled limestone entablature with curved pediment, dormers/pantiles removed 1930s, flanking groups of four 4/2 windows with 2/2 transoms, groups of three on N/E/S, brick chimneys rear and north) and west/south photo, compared with candidate render and sculpt.py.
Critique: Massing/roof 3 — hipped roof and one-story block correct, but pavilion is a plain box rather than five-sided with curved pediment, and chimneys are oversized/prominent. Openings/bays 4 — quad facade groups and triple side/rear groups with foundation windows match the documented rhythm well. Features 3 — tablet, entablature band, steps and rear basement entry present; recessed entry and voussoir arch are approximated by a flat arched window over the door. Materials/color 4 — red brick, limestone trim/foundation, dark roof match. Footprint fit 2 — identity-held ML footprint, below the score/distance bar, inflated as above.
Regression/detail check: Window groups regular, no irregular overlaps; silhouette checked — no dormers (correctly omitted, removed 1930s), chimneys present but too large, signage as blank tablet (lettering not modelled), no spire/statue.

## Independent re-judge (stage-5)
Final scores: 3.5/4/3.5/4/2 = 3.4
Verdict: HELD
Largest discrepancy: Identity/footprint remain unverified — assumptive match 31 m from NRHP point and ML footprint ~15% inflated per dimension; stage-5 model is now correctly sized (9.8x15.8 m) inside that too-big footprint, so footprint fit cannot pass.
footprintProblem: too-big
Critique: Five-sided pavilion, recessed door/voussoir arch, curved-pediment approximation and slimmed chimneys fix the stage-3 geometry faults; hipped one-story massing, quad facade/triple side window groups and red-brick/limestone palette read well in render. Regression/detail: window regularity preserved, no dormers (correct, removed 1930s), chimneys proportionate, blank Library tablet (lettering unmodelled), no spire/statue. Candidate == rounds/stage-5.gltf verified.
