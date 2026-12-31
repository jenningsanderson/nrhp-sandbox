---
nrhp_ref: 09000873
name: Gray County Courthouse (Old)
state: kansas
county: gray
city: Cimarron
address: 117 S. Main
gers_id: f0c22136-e999-4f22-ae48-39f7e84e3786
overture_version: 1
status: finished
held_reason: null
lon: -100.34883776000001
lat: 37.80632431
eave_height_m: 7.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000873.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000873.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000873
sculpt: sculpt.py
anchor:
  lon: -100.34883776000001
  lat: 37.80632431
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000009c2bef4f4e1659c09c0e098442e74240fe4e498c541659c049803fa143e742400a117008551659c011244ad63ce742402992af04521659c0b768b74c3ce742404175bd7e521659c0c1fb4fa335e7424046cdfc0f551659c09101ea1736e742408d4bb093551659c02f9c10df2ee74240bd00fbe8541659c0adeb06c02ee74240ec25d75e551659c0d421815028e74240cb338a40501659c09e56766627e742409c2bef4f4e1659c09c0e098442e74240
  bbox:
  - -100.3489732
  - 37.8058899
  - -100.3485298
  - 37.8067514
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000873 — Gray County Courthouse (Old)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: judge scores 4/4/4/3/2 = 3.4 HELD; largest discrepancy merged whole-block footprint / segment identity. Stage-5 fix applied; awaiting independent re-judge (Final scores in JUDGE.md).

## Evidence (Section 7 read; photos viewed)

Two-story brick, rectangular massing, flat roof sloping gently E-W, symmetrical east front 56 ft wide, building extends ~100 ft west to alley (Lots 8-9). Two cast-iron storefronts recessed with angled entries, plate glass, covered transoms, metal shed awnings with scalloped aprons, flanking centre stair bay door; second floor five bays separated by brick pilasters, single 1/1 wood windows, cast-iron sills/lintels, brick corbelling, dentilled sheet-metal cornice with paired eave brackets at piers; party walls N/S; south second floor parged with 3 partly enclosed windows at west, two chimneys at south roof end; rear west cantilevered enclosed sleeping porch on 3 brick piers, multi-pane windows, exposed stair, 2 man doors + 4 windows at first floor. Photo 1 front + Photo 2 storefront viewed (embedded in Text PDF; Photos PDF is placeholder). Mapillary not used — NPS text/photos were sufficient. Where the Photos PDF returned a placeholder PNG, photos embedded in the Text PDF were rendered and viewed.

## Match decision

Chosen GERS `f0c22136-e999-4f22-ae48-39f7e84e3786` v1, score 90.0, dist 0.0 m, area 2553.6 m², sources OpenStreetMap. identity_held merged footprint: point-in-footprint score 90.0 but area 2553.6 m2 / 39x95 m is the whole Main-St block row merged, not this 56x~100 ft (17.1x30.5 m) building. Modelled only the documented building segment offset within merged polygon: east face at merged east edge, centre at NRHP-point latitude; anchor remains footprint vertex-mean so geometry is offset (+5,+24.6) m from anchor. footprintProblem: merged. No separate footprint exists (next candidate 52 m away, 603 m2).
Anchor = footprint ring vertex-mean (-100.34883776000001, 37.80632431), never the NRHP point (-100.34880011699994, 37.80654664800005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/awnings as documented; lettering not modelled.
5. Stage-5 fix (judge 4/4/4/3/2): segment position verified against merged polygon + nomination and moved. Polygon plan coords rel anchor: deep north lobe v~22.5..47.2 with east frontage edge (16.7,-48)->(27.1,43.5); south of v~23 the merged mass shallows to x<~7, matching the documented one-story south neighbour, while this ~100 ft-deep building has party walls and a two-story north neighbour. Segment now sits in the deep lobe, south wall at the depth jog, east face on the Main St frontage line, axes rotated -6.5deg to the street (u -8.3..21.7, v 25.7..42.7; all four corners inside polygon, plan centre ~(10.5,33.2)). Stage-3 segment (v 16.1..33.1 unrotated) put its SE quarter outside the polygon. Geometry otherwise unchanged; footprintProblem remains merged and identity_held until a separate footprint exists.

Offset 30x17 m two-story brick block inside merged footprint, flat shed roof, 5-bay front over twin storefronts + centre door, awnings, pilasters, cornice, rear sleeping porch on piers, 2 chimneys. Eave 7.8 m by storefront+second-floor proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 09000873 Gray County Courthouse (Old)

Independent judge (not sculptor). Evidence: nomination Section 7 + photos from sculptor cache (cache-ks2-3 / cache-ks2-9), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette check. Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/4/4/3/2 = 3.4
Verdict: HELD
Largest discrepancy: merged whole-block footprint (2553.6 m2) with the 56x~100 ft building modelled as an offset segment; identity remains held despite correct segment massing
footprintProblem: merged

Critique: Two-story flat/shed-roof brick block, five regular second-floor bays over twin wide storefronts flanking centre door, pilasters, awnings, cornice band, rear sleeping porch on piers and two chimneys all match Section 7/Photo 1-2. Brick palette is plausible (renderer washes it pale). Party-wall sides correctly near-blank apart from documented south-west windows. Fix priority is footprint/identity verification, not geometry: confirm segment position within merged polygon before map placement.

Regression/detail check: window regularity and bay rhythm checked against photos; silhouette details (chimneys, dormers, porch/tower/hoods, signage/lettering not modelled) checked — see critique. No complexity added without evidence noted beyond items flagged above.

## Re-judge stage-5 (independent, not sculptor/fixer)
Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: identity still rests on a segment inside the merged whole-block footprint (2553.6 m2), though stage-5 segment is verified in the deep north lobe on the Main St frontage line, rotated -6.5deg
footprintProblem: merged
Stage-5 check vs stage-3 render/code: segment moved/rotated so it no longer spills outside the merged polygon (stage-3 SE quarter did); geometry otherwise retained — five regular second-floor bays, twin storefronts+centre door, pilasters, awnings, cornice, rear sleeping porch, two chimneys. No regression in window regularity or silhouette. Footprint fit raised 2->3; pass bar met, merged identity flag retained.
