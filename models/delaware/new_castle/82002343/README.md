---
nrhp_ref: '82002343'
name: Exchange Building
state: delaware
county: new_castle
city: Newark
address: 154-158 E. Main St.
gers_id: 63498f48-fe3d-4617-92c8-a649fb10f6cd
overture_version: 2
status: finished
lon: -75.74692420000001
lat: 39.68375234444444
eave_height_m: 7.0
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002343.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002343.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002343
anchor:
  lon: -75.74692420000001
  lat: 39.68375234444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000080bff3e6cbef52c03bcd5da681d74340fd811722ccef52c086a0b48185d7434074284355ccef52c07fa9faf087d74340f6bea728cdef52c0cc7454da87d74340f6ecb94ccdef52c07357659588d74340846d1f4dd0ef52c08524b37a87d74340014ae8d3cfef52c080e37cfb84d743408487c498cfef52c03510262081d7434080bff3e6cbef52c03bcd5da681d74340
  bbox:
  - -75.7470887
  - 39.6836281
  - -75.7468202
  - 39.6838557
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002343 — Exchange Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet independently judged). No Mapillary used; NPS
nomination text/photos sufficient.

## Evidence

Evidence: NPS Text Sec.7 + Photo 56 viewed. Three-story rectangular five-bay Second Empire, deep
mansard roof enclosing third floor, patterned slate, brick stuccoed mustard yellow with gray trim,
segmental-arched 2/2 sash, panelled shutters 1st+2nd south facade, third-floor dormer windows with
heavy pedimented cornices, molded cornice with notched brackets at roof base, narrow exterior
chimney centre of main facade, three E. Main entrances, double doors NE rear. Parcel 70 ft frontage
x 91 ft depth on Choate St. MATCH REASSIGNED: matches-file top candidate 7e6ddc90 'Willard Hall
Education Building' (score 90, point-in-footprint, 2304 m2) is ~720 m west of 154-158 E. Main --
NRHP point (-75.75530,39.68358) contradicts the E. Main/Choate address. Chosen 63498f48 'Klondike
Kate's' v2, 444 m2, 23.0x25.2 m at 39.68361,-75.74694 (Klondike Kate's occupies the Exchange
Building ground floor). Identity confident by occupant/address/size (frontage ~21 m vs 70 ft
parcel). Anchor unverified.

## Match decision

REASSIGNED: top candidate 7e6ddc90 'Willard Hall Education Building' score 90/2304 m2 rejected (~720 m west, displaced NRHP point). Chosen 63498f48 'Klondike Kate's' v2, 444 m2 at E. Main/Choate; occupant + 70 ft frontage converge.
NRHP point [-75.75529655299994, 39.68358233400005] (never the anchor). Anchor = primary footprint
ring vertex-mean (-75.74692420000001, 39.68375234444444), unverified.
Footprint problem: slightly skewed rectangle; mansard dormer counts from Photo 56 (south/west seen, east inferred).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/porches/chimneys/dormers as documented; lettering not modelled.

Heights: eave 7.0 m, total 11.4 m. Cornice 7.0 m (2 stories below mansard), mansard top 11.4 m (3rd floor in roof) from Photo 56; no Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring/comments.

## Uncertainties

- slightly skewed rectangle; mansard dormer counts from Photo 56 (south/west seen, east inferred).
- Heights are photo-proportion estimates; Overture height (where present)
  is recorded in the match evidence and not used as total height.
- Pending independent judge; status held, quality not yet scored.

## Stage 5 fix (NF21)
Judge largest discrepancy addressed: shallow hip replaced by a deep steep
(~67°) patterned-slate mansard frustum inset only 1.7 m over its 4.05 m rise,
enclosing the third floor, with slate course bands, shallow upper slope and
flat crown (Photo 56). Dormers made smaller/tall-narrow (0.92x2.0 m, depth
0.95) set into the slope with grey pediment caps. Related: ground-floor
shutters/window removed from door bays (shutters now ground window bays +
all second-floor bays); cornice/plinth/chimney cap in documented grey accent
instead of cream trim. Render checked: steep mansard silhouette and dormers
read; no added complexity beyond photo evidence. candidate.gltf copied to
rounds/stage-5.gltf (cmp identical).

## Judge reviews

# Judge review — 82002343 Exchange Building (NJ20, separate critical judge, did not sculpt)

Final scores: 3.0/3.5/3.0/3.5/3.5 = 3.3
Verdict: HELD
Largest discrepancy: The deep steep mansard is modelled as a shallow hip/pyramid roof with oversized boxy dormers, so the third floor does not read as enclosed in a patterned-slate mansard as in Photo 56.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity confidence: confident (reassigned) — Willard Hall candidate ~720 m west contradicts 154-158 E. Main St./Choate; chosen 63498f48 'Klondike Kate's' (Exchange Building ground-floor occupant), 444 m2, ~70 ft frontage.

Justification: NPS Text Sec.7 + Photo 56 (cache-NC18) viewed; candidate rendered to judge-scratch-NJ20/82002343-render.png and viewed. Massing 3.0: three-story rectangular five-bay block and flat mansard crown correct in extent, but hip inset makes roof slope far too shallow. Openings 3.5: five regular segmental-arched south bays, three E. Main entrances, west/east/rear sash and NE double doors present; panelled shutters are also placed across ground-floor door bays, a regularity error. Features 3.0: dormers on S/W/E, cornice with brackets, narrow centre-facade chimney and storefront awning present; dormers lack heavy pedimented cornices and project too far. Materials 3.5: stucco wall texture averages ~(0.78,0.62,0.28), exactly WALL mustard yellow (textured, baseColorFactor null); roof baseColor (0.36,0.38,0.44) slate and grey accent (0.42,0.44,0.46) right, but trim baseColor (0.88,0.83,0.72) cream not documented grey trim. Footprint 3.5: skewed rectangle approximated in uv frame at correct frontage/depth; east dormer count inferred.

## Re-judge — stage 5 (NR18, separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Dormers are now tall/narrow in the steep mansard but their pedimented cornices are still token grey caps, and the flat crown remains broad.
footprintProblem: none
Justification: Photo 56 (cache-NC18) + stage-5 render (judge-scratch-NR18) viewed; candidate == rounds/stage-5.gltf. Stage-5 fix verified: shallow hip replaced by deep ~67° mansard frustum enclosing third floor with slate course bands, smaller dormers (5S/4W/3E), ground shutters removed from door bays, cornice/plinth/chimney cap in grey accent — no regression in five-bay regularity or silhouette. Materials palette: wall textured mustard stucco (baseColorFactor null, texture mean per prior judge ~(0.78,0.62,0.28)), roof [0.36,0.38,0.44] slate, accent [0.42,0.44,0.46] documented grey trim, trim [0.88,0.83,0.72] cream residual. Identity confident (reassigned, Klondike Kate's occupant at 154-158 E. Main).
