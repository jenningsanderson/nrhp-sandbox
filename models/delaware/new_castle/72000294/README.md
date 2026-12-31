---
nrhp_ref: '72000294'
name: Masonic Hall and Grand Theater
state: delaware
county: new_castle
city: Wilmington
address: 818 N. Market St.
gers_id: e1bc1dff-1b3b-40b1-b708-8784cc84fbb4
overture_version: 1
status: finished
lon: -75.54857744
lat: 39.74376699
eave_height_m: 14.5
total_height_m: 18.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000294.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000294.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000294
anchor:
  lon: -75.54857744
  lat: 39.74376699
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000052e79b7e1ae352c037dec25f38df434062156f641ee352c08ed59c723bdf43403dd7f7e120e352c0270fb0fb33df43400df736a220e352c09e59b7e633df43409d8ce0351ee352c004e3e0d231df43402da924fc1ce352c03a58ffe730df4340621ba7d71ce352c06461e35531df4340e9fd350f16e352c0317a6ea12bdf434043215dc713e352c02eecc44032df4340a51309a61ae352c03d597be937df434052e79b7e1ae352c037dec25f38df4340
  bbox:
  - -75.548882
  - 39.743519
  - -75.5480822
  - 39.7440017
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000294 — Masonic Hall and Grand Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet judged).

## Evidence

NPS Text Sec.7 + Photos viewed (cast-iron facade at night looking east from Market St.; interior balcony). Second Empire Masonic Temple/Grand Opera House (1871, Charles L. Carson): entire facade cast iron on structural steel, originally painted light cream (almost white), first-floor columns covered by modern storefronts, fourth floor capped by slate mansard roof (since oversimplified), bronzed/gilded iron crestings and raised cupola/flagpole removed, 92 by 211 foot four-story structure. Photo facade: ground storefronts with central marquee, two tiers of tall arched windows, mansard dormers, central pedimented pavilion.

## Match decision

REASSIGNED from top candidate f8b96d69 (score 90.0, point-in-footprint, 1133.9 m2, unnamed sub-footprint of the same building) to candidate 1 e1bc1dff 'Grand Opera House', score 39.7, dist 0.3 m, area 1684.3 m2: its 28.5 x 63.5 m plan (frame 62.7 deg) matches the nomination 92 x 211 ft (28.0 x 64.3 m) and the name; the top footprint is only part of the building. Facade is the v=23.5 end (Market St, NW); west-side notch simplified to full rectangle. Anchor unverified.
Chosen GERS e1bc1dff-1b3b-40b1-b708-8784cc84fbb4 v1, score 39.7, dist 0.3 m,
area 1684.3 m2, Overture height None, name "Grand Opera House",
evidence ['dist 0.3m']. NRHP point [-75.54852563899993, 39.743643837000036] (never the anchor).
Anchor = footprint ring vertex-mean (-75.54857744, 39.74376699), unverified.
No Mapillary used; NPS nomination photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   pent eaves/cornices/chimneys/dormers as documented; lettering not modelled.

Heights: eave 14.5 m, total 18.6 m. Mansard base/eave 14.5 m, total 18.6 m (four stories + slate mansard, Photo proportions; Overture height null, 4 floors). Removed cupola/cresting not modelled.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Complexes: only the matched building
is modelled; other contributing buildings are flagged above, not modelled.

## Uncertainties

Anchor unverified; footprint is Overture 2026-12-16.0 as matched. Heights
from photo proportions/storey counts where Overture height is absent or
implausible. Judge review pending (status held).

## Stage 5 fix (HELD rework)

Largest discrepancy fixed: the slate mansard no longer hips over the full 63.5 m depth; it is confined to the Market St facade zone (front ~10 m, v=13.5..23.5) with a plain flat auditorium roof behind at 14.95 m. Related: central pedimented pavilion strengthened/proud of the mansard, photo dormer row (wide end/centre dormers, narrow between, centre dormer above pediment, apex = stated total 18.6 m), 13 regular arched facade bays per tier with cast-iron pilasters between, invented arched side/rear windows replaced by plain rectangular openings, and stone texture replaced by plain cream stucco for the painted cast-iron facade. Footprint/GERS/anchor unchanged. Render checked vs nomination facade photo: mansard/pavilion identity now reads at the facade end only; rear mass is a plain flat-roofed block.

## Judge reviews

# Judge review — 72000294 Masonic Hall and Grand Theater (NJ5, separate critical judge, did not sculpt)

Final scores: 3.0/3.5/3.0/3.0/4.5 = 3.40
Verdict: HELD
Largest discrepancy: Slate mansard is a hip roof over the full 63 m depth, swamping the block; the mansard/pavilion identity belongs to the Market St facade.
footprintProblem: none

Justification: Massing/roof 3.0 — four-storey block, mansard, central pedimented pavilion and marquee present, but the full-depth hip mansard and weak pavilion flatten the Second Empire silhouette; geometry tops at 18.0 m vs stated 18.6 m. Openings/bays 3.5 — facade two tiers of tall arched windows (9/8+centre), ground storefronts and central entrance match the night photo rhythm and are regular; only six mansard dormers vs the denser photo row, and arched windows are invented on the long side/party walls. Features 3.0 — string courses, marquee and dormers present; cast-iron columns/ornament that define the facade are absent (removed cresting/cupola correctly omitted). Materials/color 3.0 — cream palette is right for the painted cast iron, but stone texture is the wrong material read. Footprint fit 4.5 — reassignment is well evidenced: 'Grand Opera House' footprint 28.5 x 63.5 m vs nomination 92 x 211 ft (28.0 x 64.3 m), 0.3 m away, superseding the unnamed sub-footprint; west notch simplified to a rectangle.
Identity confidence: high — reassigned footprint name plus near-exact nomination dimensions; the rejected top candidate was only part of the same building.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/4.0/3.5/3.5/4.5 = 3.80
Verdict: PASS
Largest discrepancy: Rear auditorium is a plain dark flat-roofed block with generic side openings and the cast-iron ornament is only suggested by pilasters/bands.
footprintProblem: none
Justification: Candidate verified identical to rounds/stage-5.gltf (md5 match) and rendered. Stage-5 fix addressed the largest discrepancy: slate mansard is now confined to the Market St facade zone with a flat auditorium roof behind, instead of a full-depth hip. Massing/roof 3.5 — four-storey block, facade mansard, proud central pedimented pavilion and centre dormer apex at stated total; rear mass remains coarse. Openings/bays 4.0 — 13 regular arched bays per tier match the night facade photo count/rhythm, ground storefronts/central entrance present, invented arched side windows replaced by plain rectangular openings; no regression. Features 3.5 — pilasters between bays, string courses, marquee, wide end/centre and narrow intermediate dormers per photo; removed cresting/cupola correctly omitted, fine cast-iron ornament absent. Materials/color 3.5 — plain cream stucco now reads as painted cast iron rather than stone, slate mansard. Footprint fit 4.5 — unchanged reassigned 'Grand Opera House' footprint 28.5x63.5 m vs nomination 92x211 ft, west notch simplified. Identity confidence: high — name plus near-exact dimensions; rejected top candidate was a sub-footprint of the same building.
