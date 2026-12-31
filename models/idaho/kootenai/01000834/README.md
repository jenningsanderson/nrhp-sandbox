---
nrhp_ref: 01000834
name: Kootenai County Jail
state: idaho
county: kootenai
city: Rathdrum
address: 802 Second St.
gers_id: ba7b1233-af17-484e-8108-c376c7ad5b88
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: too-big
identity_confidence: high
lon: -116.894344675
lat: 47.81121125
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000834.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000834.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000834
sculpt: sculpt.py
anchor:
  lon: -116.894344675
  lat: 47.81121125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000df933df83f395dc0ed287398d4e74740db80199d3d395dc024343800d1e747403b6178db3b395dc0beaa0e14d3e74740ff428f183d395dc0347914f8d4e74740e7ec53443c395dc00a3ce6f2d5e74740293ba2e73b395dc05d82f865d5e74740ee844d533a395dc056d3f544d7e747405ead24c33b395dc0497b2876d9e747409fad83833d395dc0d983ff63d7e747404c5304383d395dc033fd12f1d6e7474069520aba3d395dc0394ab956d6e74740810706103e395dc0eb0896d9d6e74740df933df83f395dc0ed287398d4e74740
  bbox:
  - -116.8945294
  - 47.8110657
  - -116.8941849
  - 47.8113239
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000834 — Kootenai County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

1892 one-and-half-story brick jail, pyramidal roof front section 37x27ft, rear section 34x26ft slightly narrower/lower hipped roof, faces northwest, symmetrical 3-bay facade, center projecting bay tall round-arched entry, side bays 2/2 sash first story and narrow barred four-pane bands upper, two narrow round-arched windows center upper, side walls two 2/2 each, gabled dormer north wall fish-scale shingles, rear three tall narrow barred windows per wall, belt courses, two corbeled brick chimneys, painted brick in photos. Belfry removed, not modelled.

## Match decision

named Westwood Historical Society dist2.5m; outline 298m2 includes side merged fabric, documented front+rear inset on NW-SE axis, side fabric demoted low.
Anchor = footprint ring vertex-mean (-116.894344675, 47.811211250), never the NRHP point
(-116.89444475199997, 47.81107699200004). Overture 2026-12-16.0, GERS ba7b1233-af17-484e-8108-c376c7ad5b88 v2,
score 37.5, dist 2.5m, area 298.5m2.
footprintProblem: too-big. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 45deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 6.4 m / total 9.6 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.81, 0.79, 0.73, 1], roof [0.36, 0.33, 0.31, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: merged side fabric identity unknown; barred windows plain sash. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (judge HELD round)

Demoted merged side slabs shrunk (3.4m wide) and lowered to 1.1m so the inset jail at documented 37x27ft/34x26ft dominates in plan and elevation; both corbeled chimneys embedded with caps (no floating).
`rounds/stage-5.gltf` = `candidate.gltf` (clean no-args sculpt.py, FOOTPRINTS ring-mean anchor unchanged). Rendered 4 azimuths; no floating parts; plain sash, dark glazing [0.10,0.14,0.18]. Awaiting independent re-judge; JUDGE.md unchanged.

## Judge reviews

Scores: 3.5/3.5/3/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: Demoted merged side slabs flank and dominate the inset jail
footprintProblem: too-big
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Detached demoted merged-fabric slab still flanks the inset jail (too-big cap)
footprintProblem: too-big
