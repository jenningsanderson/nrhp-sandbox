---
nrhp_ref: 05001338
name: Dayton Community Hall
state: wyoming
county: Sheridan
city: Dayton
address: 410 Bridge St.
gers_id: 6900538a-a899-42b0-ad10-a2667f26ccc2
status: held
lon: -107.26376858
lat: 44.87606907
eave_height_m: 3.6
total_height_m: 6.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001338.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001338.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001338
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
    iteration continues; reassigned/provisional footprint from local Overture extract;
    ~9m west extension unmodelled, placement provisional
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -107.26376858
  lat: 44.87606907
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0 (local extract; not in match-file candidates)
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000b000000fe0c6fd6e0d05ac047a753c3237046403214c149e4d05ac047a753c3237046403214c149e4d05ac0068ab37d2370464096d69585e5d05ac0068ab37d2370464096d69585e5d05ac09cb11ead20704640b93e07f1dcd05ac03171f5ad20704640b93e07f1dcd05ac0d05c4cd82370464075cd3f55e0d05ac0d05c4cd82370464075cd3f55e0d05ac041182e6123704640fe0c6fd6e0d05ac041182e6123704640fe0c6fd6e0d05ac047a753c323704640
  bbox:
  - -107.2640089
  - 44.8759972
  - -107.2634852
  - 44.8760939
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; reassigned/provisional footprint from local Overture extract;
  ~9m west extension unmodelled, placement provisional
---

# 05001338 - Dayton Community Hall

Bespoke `sculpt.py` (no arguments, writes `candidate.gltf`; `--stage 1|2|3`
reproduces rounds). Rounds in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate, hash-verified). `render.png` rendered and compared with
nomination photos. No generic generator, no photo textures. Index/county
README are the coordinator's; not touched.

## Evidence
NPS Text Section 7 and Photos PDF read/viewed (cache-first, fetched
2026-12-30): 1936 WPA peeled-log hall, 37.5x105 ft, concrete foundation,
hipped asphalt roofs, enclosed east porch with double door flanked by
20-over-20 windows and ramp, west kitchen appendage, rock north chimney
~10 ft wide rising ~10 ft above eave, five paired 12-over-12 windows
north and south. SAH Archipedia (substitute, labelled) confirms 36x80 ft
main block, dark-brown logs, white surrounds, green shingles.

## Match decision / footprintProblem
Match-file candidates cluster ~285 m south of the NRHP point, none fits
32x11.4 m, and the NRHP point itself is ~750 m east of the Bridge/Third
corner. **Reassignment flagged:** 6900538a v2 from the local Overture
2026-12-16.0 extract, 41.4x10.7 m at the corner, NS width matching
37.5 ft, east edge on Bridge St. footprintProblem: ~9 m longer EW than
documented 105 ft (merged/ML west extension); documented 32 m building
modelled anchored to east facade, west extension unmodelled. Identity
provisional pending judge/coordinator index reconciliation.

## Stages, palette, heights
Stage 1 log main block/porch/kitchen massing with hip roofs; stage 2
doors, paired windows, rock + brick chimneys; stage 3 log-course bands,
porch log base, deck/ramp, corner posts. Dark brown log walls, green-grey
roofs, white trim. Eave 3.6 m, ridge 6.2 m, chimney cap 6.85 m
(total_height_m 8.4 is a conservative envelope incl. chimney above ridge).

## Gaps
West footprint extension unmodelled; interior/stage/trusses not modelled;
porch enclosure siding simplified; outhouse (noncontributing context) omitted.

## Stage 5 fix round (HELD, PENDING-REJUDGE)
Stage-3 judge: HELD, mean 2.70 (Massing/Openings/Features 3.0,
Materials 2.5, Footprint 2.0), footprintProblem: too-big.
Fixes: rock chimney narrowed to documented 3.0x0.76 m (10x2.5 ft),
grey stone with pale coursing bands (was pale cream slab); east porch
windows widened to photo-scale 20-over-20 multi-lite with white
surrounds, white solid double door + centre seam, pediment gablet and
hall sign plaque; side windows rebuilt as five regular paired
12-over-12 sets north (2 NE + 3 NW of chimney) and south at photo
scale, plus SW hoppers and paired 6/6 kitchen sliders; foundation and
entry deck cream slabs (visual overshoot) replaced by foundation band
and dark wood ramp with rails; roof desaturated to grey-green asphalt
(SAH: green shingles); total height corrected to 6.85 m chimney cap.
Regression/detail check: openings regular paired rhythm, no dormers
(none evidenced), chimneys = rock north + kitchen brick only, no
unevidenced complexity added; log-course bands/corner posts removed.
Unresolved: identity/footprint convergence still provisional —
6900538a reassigned, ~9 m west extension unmodelled, documented 32 m
hall anchored to east facade. Needs index reconciliation by
address/parcel/imagery or rematch in latest Overture (coordinator;
index not touched). Mapillary: no panoramas within 300 m (checked
2026-12-30). `sculpt.py` is clean standalone no-arg stage 5;
`candidate.gltf` = `rounds/stage-5.gltf` (hash-identical, verified
fresh run); render.png re-rendered SE viewpoint vs nomination photos.

## Judge reviews

# 05001338 — Dayton Community Hall — Stage 3 Judge Review

Independent judge: separate critical judge, not the sculptor. Ship-everything/honest-quality rules apply: held models ship with scores recorded; a hold is not withholding.

Identity: reassigned
footprintProblem: too-big

## Evidence summary
NPS Text Section 7 and Photos viewed in cache: 1936 peeled-log hall 37.5x105 ft (11.4x32.0 m), hipped asphalt roofs, enclosed east porch with double door flanked by 20-over-20 windows and ramp, west kitchen appendage, ~10-ft-wide rock north chimney rising ~10 ft above eave, five paired 12-over-12 windows on north and south. Candidate verified byte-identical to rounds/stage-3.gltf (md5 fceb3e2159ab3e2ea9e477e42683c6b0).

## Scores
| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 2.5 |
| Footprint | 2.0 |
| Mean | 2.70 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 2.70 vs required >=3.5; categories below 3: Materials, Footprint; footprint 2.0 vs required >=3. Provisional/reassigned/merged identity, inferred form, unmodelled principal resources, or footprint fit <3 cannot be passed on component appearance.

## Largest discrepancy
Identity/footprint convergence fails: the modelled GERS 6900538a was reassigned from a local Overture extract, was not among match candidates, and is 41.4x10.7 m — about 9 m (29%) longer than the documented 105-ft building. The documented 32 m hall is anchored to the east facade and the west extension is simply unmodelled, so placement/scale on the map are provisional, not established.

## Other discrepancies
- Rock chimney renders as a pale cream slab, not dark rock masonry, and reads wider/flatter than the nomination photos; kitchen brick chimney is similarly dark-blocky.
- East porch windows/door read as dark voids; the white multi-lite 20-over-20 character and T-111 enclosure band are not legible. Paired side windows are present in count but dark and oversized-looking.
- Roof is green-grey rather than weathered asphalt grey; log walls are plausible dark brown but course banding is faint. The pale foundation/deck planes in render.png are thin boxes in sculpt.py, not a massing block, but they visually overshoot the south/east edges.

## Fixes
- Reconcile identity in the county index: prove 6900538a is 410 Bridge St by address/parcel/imagery convergence or rematch in latest Overture; do not pass on reassignment alone.
- Resolve the 9 m west extension — model it if real (with evidence) or shrink/re-anchor the hall to the documented 32.0 m length within a corrected footprint.
- Recolour/texture the rock chimney as stone, narrow it to ~3.0x0.76 m, and give porch/side windows white surrounds and visible multi-lite subdivision.
## Re-judge (stage 5)

Independent critical re-judge: I did not sculpt or fix this model. Candidate verified hash-identical to `rounds/stage-5.gltf` (sha256 c062170943db…). Render compared with the cached NPS nomination photos/text summary in README; no new NPS fetch needed.

Identity: reassigned/provisional
footprintProblem: too-big

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 3.10 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 3.10 vs required >=3.5; Footprint 2.0 is below both the no-category-below-3 rule and the footprint-fit >=3 rule. The reassigned/provisional identity and unmodelled west extension cannot be passed on the improved component appearance.

## Largest remaining discrepancy

Identity/footprint convergence is still unresolved: GERS 6900538a was reassigned from a local Overture extract, was not among the match candidates, and at 41.4x10.7 m is about 9 m longer EW than the documented 37.5x105 ft (11.4x32.0 m) hall. The documented building is anchored to the east facade and the west extension is unmodelled, so map placement/scale remain provisional rather than established.

Improved vs stage 3, per fix: rock chimney narrowed to the documented 3.0x0.76 m and no longer a pale cream slab (improved in size, though see below); east porch 20-over-20 windows, white double door with centre seam, pediment gablet and sign plaque now read at photo scale (improved); five regular paired 12-over-12 side sets north and south plus kitchen sliders replace the dark oversized-looking openings (improved); cream foundation/deck overshoot replaced by a foundation band and dark wood ramp with rails (improved); roof desaturated toward grey-green asphalt and total height corrected to the 6.85 m chimney cap (improved). Mean 2.70 -> 3.10.

Regressed / not fully fixed: the rock chimney is built in the roof material and renders dark green-grey, nearly the roof colour, rather than mottled grey/tan rock masonry; its pale coursing bands are barely legible in render.png. Log walls remain flat dark brown with little course legibility.

Regression/detail check: openings keep a regular paired rhythm with no invented dormers; chimneys are only the rock north chimney and kitchen brick chimney; no unevidenced complexity was added and the removed log-course bands/corner posts do not leave a silhouette error. The east porch, ramp, sign and hip roofs match the nomination-photo silhouette.

Next fixes: (1) coordinator/index reconciliation proving 6900538a is 410 Bridge St by address/parcel/imagery convergence, or a rematch in the latest Overture — this is the pass blocker; (2) resolve the ~9 m west extension with evidence (model it if real, otherwise correct the footprint/anchor to the documented 32.0 m length); (3) recolour the rock chimney as stone (grey/tan, not roof green) with legible coursing.
