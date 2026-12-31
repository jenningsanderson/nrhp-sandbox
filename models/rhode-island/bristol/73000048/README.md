---
nrhp_ref: '73000048'
name: Bristol County Jail
state: rhode-island
county: Bristol
city: Bristol
address: 48 Court St.
gers_id: 08fa5df1-6e60-4656-a290-12c33c55df01
overture_version: 2
status: finished
lon: -71.27514068333333
lat: 41.66956761666667
eave_height_m: 7.4
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000048.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000048.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000048
sculpt: sculpt.py
anchor:
  lon: -71.27514068333333
  lat: 41.66956761666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009d75d7239ed151c0e94317d4b7d54440df22e6489dd151c0ecdff599b3d544402101a3cb9bd151c0868a1645b4d5444075029a089bd151c02fade17db0d54440d58338c599d151c058e4d70fb1d54440f2f2cf679bd151c0e9e1ba18b9d544409d75d7239ed151c0e94317d4b7d54440
  bbox:
  - -71.2752771
  - 41.6694486
  - -71.2750104
  - 41.6697112
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 13ca682f-2f7f-499a-9dd0-4a0ed951681c
  judge_agent: 78e283ea-5b69-4154-a0d5-c243c948fae3
  fix_agent: 103dad3d-b0a3-4285-8cda-c29fdcf95a25
  rejudge_agent: fd7ab70b-7c42-40c8-bd78-ea248aa1648b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000048 — Bristol County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (Section 7 read; nomination photos viewed)

- 1828 gable-roofed two-and-a-half-storey stone-walled jail, five-bay front faces north on Court St, 36ft wide by 46ft deep (OCR dimensions), severe rubble exterior devoid of embellishment, 21in stone walls.
- 1859 two-storey rear (south) addition offset east, cut granite 20ft wide by 43ft deep, flat roof, barred windows a full two stories, two galleries of five cells.
- Deeply recessed Greek Revival front entrance with newer doors/transom and bracketed wooden Victorian hood over sidewalk; east kitchen entrance, rear fanlight entrance; 12/8 and 12/12 sash mostly changed to 2/2; two original internal brick chimneys, eastern removed above first floor.
- Photo p.1: stone front gable, 5 bays, attic pair, hood over centre door, long east side with tall windows and tall brick chimney near front.

## Match decision

Chosen 08fa5df1 score 37.1 dist 2.9m area 303.5m2; in 17deg frame it is exactly main block 14.6x14.9m plus south-east rear addition 6.7x13.3m, matching 1828 block + 1859 addition. Rejected 9b17a7e9 named Bristol Town Hall (score 33.6 inflated by name similarity, 24.5m west), e70b1f03/8aa64240 neighbours, af9539d4 Bristol Oyster Bar. Identity confident. Anchor = footprint ring vertex-mean (-71.27514068333333, 41.66956761666667),
never the NRHP point (-71.27506187899996, 41.66968321000007).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.4m (2.5 storeys), ridge 10.4m, chimney 11.5m, flat addition 7.3m; Overture height 3.86m rejected as ML under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is not modelled.

## Stage-5 fix round (judge HELD, 3.10)

Addressed largest discrepancy first: main block shrunk from 14.6 m to the
documented 36 ft (11.0 m) wide x 46 ft (14.0 m) deep, rooted on the
footprint front line and centre, five bays kept with tightened spacing;
addition set to documented 20x43 ft (6.1x13.1 m) offset east.
GERS/footprint/anchor unchanged. Second/addition chimney deleted — only
the surviving western chimney remains (eastern was removed above first
floor). Dark rubble-stone main walls differentiated from pale cut-granite
addition, whose roof is now unambiguously flat with a parapet/cornice
band. Bars added to the tall addition windows in a five-cell gallery
rhythm on the east face, recessed front entrance given a dark recess panel
behind the bracketed hood, east kitchen door and rear fanlight door added
on the exposed rear segment. Regression check vs stage-3: regular five-bay
front and attic pair kept, no dormers/finials/signage invented, chimney
count now matches text/photo. Unimplemented: none of the judge's concrete
items; side bay count (3/side) remains inference. Verified
`uv run python sculpt.py` exit 0, `rounds/stage-5.gltf` = candidate,
rendered and compared with stage-3 and nomination photo p.1. Front-matter
quality/status untouched.

## Judge reviews

# Judge — 73000048 Bristol County Jail (independent, did not sculpt)
Final scores: 3/3.5/3/3/3 = 3.10
Verdict: HELD
Largest discrepancy: Main block is too wide (14.6 m vs documented 36 ft / 11.0 m), stretching the five-bay stone front, and a second chimney is modelled though the eastern chimney was removed above first floor.
footprintProblem: too-big

## Per-category justification
- Massing/roof 3: 2.5-storey gabled main block plus flat-roof rear addition offset east is the right composition; main block overscale in width, addition roof slab reads pitched/triangulated in render rather than flat granite block.
- Openings/bays 3.5: Five-bay front, attic pair, centre door, regular side bays and full-height barred addition windows match text/photo; side 4-bay grid is inferred, east kitchen/rear fanlight entrances missing, addition windows are plain tall slits without bars/gallery rhythm (five cells).
- Features 3: Bracketed hood over centre door, steps, tall chimney near front; second chimney at addition junction contradicts removal of eastern chimney, hood is a pale slab, no recessed Greek Revival entrance depth.
- Materials/color 3: Pale ashlar stone is plausible for granite addition but main rubble stone in photo is much darker/rougher; both blocks share one beige material, roof plain dark.
- Footprint fit 3: Shape (main + SE addition) matches and addition 6.7x13.4 m fits 20x43 ft, but main width/depth vs 36x46 ft is inflated; identity otherwise confident.

## Identity / regression-detail
Identity confident (Town Hall candidate correctly rejected); concern is oversize main footprint, not wrong building. Bay rhythm regular, no dormers/finials/signage invented; chimney count is the silhouette error.

## Concrete fix instructions
1. Reconcile main-block width with 36 ft documented front (or document footprint evidence for 14.6 m); keep five bays but tighten spacing if shrunk.
2. Delete the second/addition chimney; keep only the surviving tall brick chimney, correctly placed.
3. Differentiate dark rubble main walls from cut-granite addition; make addition roof unambiguously flat with parapet/cornice band.
4. Add bars to addition windows, recessed front entrance, east kitchen and rear fanlight doors.

## Re-judge stage-5 (independent, did not sculpt or fix)
Re-judge scores: 3.5/4/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Main block now sits inside an oversize footprint outline with the side gaps unexplained, and its dark rubble walls are a flat uniform tone; side bay count (3/side) remains inference.
footprintProblem: too-big

Justification: Massing 3.5 — 2.5-storey gabled main block at documented 36x46 ft plus flat-roof rear addition offset east at documented 20x43 ft, parapet/cornice band makes the flat roof unambiguous. Openings 4 — five-bay front with attic pair and centre door, barred full-height addition windows in five-cell gallery rhythm, east kitchen and rear fanlight doors added. Features 3.5 — bracketed hood over a recessed entrance, steps, and only the surviving western chimney (eastern chimney correctly deleted). Materials 3.5 — dark rubble main differentiated from pale cut-granite addition as in the photo; main tone flat, roof plain dark. Footprint 3.5 — documented dimensions restored and identity confident, but the Overture outline remains larger than the documented building and the excess is not explained as it is at Longfield.
Prior discrepancy fixed? Yes — main-block width and second-chimney errors corrected; materials, flat roof, bars, recess and side/rear doors implemented.
Regressions vs stage-3: None material; five-bay rhythm and attic pair kept, no dormers/finials/signage invented, chimney count now matches text/photo. Candidate verified identical to rounds/stage-5.gltf; rendered rejudge-render.png and compared with stage-3 and nomination photo p.1.
