---
nrhp_ref: '94001418'
name: Bank of Oberlin
state: kansas
county: decatur
city: Oberlin
address: 187 S. Penn
gers_id: bfad9078-fc3b-44cf-93bb-40eee696e1d1
overture_version: 4
status: finished
held_reason: null
lon: -100.529522525
lat: 39.81978654375
eave_height_m: 7.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001418.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001418.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001418
sculpt: sculpt.py
anchor:
  lon: -100.529522525
  lat: 39.81978654375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000021000000689d4c37e42159c0a116de40dce843408b000231e42159c067d65240dae8434029dda7f4dd2159c021ee450fd7e84340f3f45b85de2159c0e0d4acd804e94340322bca5be42159c01a57b7d507e943405072874de42159c0a51e584403e9434019879fa4e52159c040e31d3b03e94340738ae99de52159c0beae152301e94340447fb273e42159c023ea4f2c01e9434067e2676de42159c07764ac36ffe8434043c13170e52159c03ca81f2fffe84340d2641069e52159c06d4c99e5fce843406e2f0ed3e32159c0d2736616fce843403d015eb0e52159c042be3a7df3e8434073a1f2afe52159c0f596bc4bf3e8434032b89c01e42159c0add05158f3e84340081cae7ae52159c034b3e08fece843409225cee5e12159c05c40c3f6eee84340638a28dce12159c0645122d3ebe8434051f4c0c7e02159c022d85d45ebe84340baac78d9e52159c0f92a9e1febe843401fd1a9d0e52159c0488c9e5be8e84340cdef8f52e42159c0d6468666e8e8434026f3d94be42159c08ac91b60e6e8434043345fcae52159c0fb0e3455e6e84340def824c1e52159c03e0a325de3e8434017f950fdde2159c020f1868fe3e843402f3b1ff9de2159c06e4c4f58e2e843407fc575e7e42159c03362b02ce2e8434038e801e2e42159c063be7273e0e843404b17ac82e22159c099751085e0e84340c87dab75e22159c05a50734ddce84340689d4c37e42159c0a116de40dce84340
  bbox:
  - -100.5296539
  - 39.8190631
  - -100.5291721
  - 39.8205516
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 80b655de-7ee1-4fe1-b6f0-89ac61886bfc
  judge_agent: 070a3a21-6d33-4451-ae3c-0c96046edb16
  fix_agent: 76c236b9-0b45-455f-90d6-1c51a6a038bd
  rejudge_agent: eaa83a2a-5d5a-4113-9574-86edc5d6f978
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001418 — Bank of Oberlin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (fix round, = candidate).
Status held: judged HELD; fix round stage-5 awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos viewed (1993 NW views + c.1900 streetscape). c.1886 two-story red brick Italianate, limestone base/sills painted white, pressed-tin arches/stringcourses/cornices/pediments painted white, measures 28 ft N-S x 60 ft E-W, south+east facades, main entrance at 45-degree chamfered SE corner reached by five semicircular limestone steps, double glazed door + transom, pediment/frieze above (once FIRST NATIONAL BANK), cartouche. South facade: four two-part flattened-arch windows grouped in pairs + two doors at grade, eight single arched windows grouped in pairs above, herringbone/sawtooth recessed brick panels, bulls-eyes where arches meet. East facade: one three-panel window + door to second floor, three windows above (pair+single). Cornice enlarged dentils/scalloped half-circles, brackets with antefixes. One-story garage at west end.

## Match decision

Chosen GERS score 90.0 point-in-footprint but area 4892.2 m2 / bbox 41x164 m is a MERGED Microsoft-ML strip of the whole Penn Street block - explicitly not the bank alone (bank is 156 m2 by nomination dimensions). No separate bank footprint exists in candidates (next 140.5 m2 at 24.4 m is a different small building west). Identity of the merged footprint as containing the bank is confident (point inside, south end); footprint fit held/merged. Model placed at south end aligned to footprint west edge, documented size, chamfered SE corner.
Chosen GERS `bfad9078-fc3b-44cf-93bb-40eee696e1d1` v4, score 90.0, dist 0.0 m,
area 4892.2 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-100.529522525, 39.81978654375), never the NRHP point
(-100.52931099399996, 39.81930446400003).

## Model / stages / palette / heights

Offset within merged footprint frame (u=east/v=north, anchor=merged ring vertex-mean): bank rect u[-11,7.3] v[-62,-53.5] = 18.3x8.5 m (60x28 ft), SE corner chamfered via prism, flat roof behind pressed-tin cornice, west one-story garage. Stage1 massing; stage2 south 4+2 doors / 8 upper arched, east 3-panel+door / 3 upper, chamfer entrance; stage3 white tin stringcourses/cornice/brackets, semicircular steps approximated, cartouche block. Eave 7.6/total 8.3 m photo proportion.

1. Massing: footprint-rooted block/roof per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/signage/steps as documented; lettering not modelled.

Gaps/inference are flagged in held_reason and above; unseen elevations follow the
documented rhythm. Mapillary: checked only where NPS evidence was insufficient
(see Evidence); no Mapillary imagery used in this model.

## Fix round (stage 5)

Bank shifted +18.7 m east within the merged footprint: east facade/chamfer now at u=26.0 on the Penn Street edge (footprint east edge u~27-30 at this latitude), NRHP point (u=18.1, v=-53.3) inside the bank, documented 60x28 ft size and west garage retained (garage u[4.2,7.7], bank u[7.7,26.0] v[-62,-53.5]). Eight upper south windows regrouped as four documented pairs; cartouche moved onto the chamfer facade as a white pressed-tin panel (not a roof slab); five entrance steps. Merged-footprint flag stands.
Regression check vs stage-3: no complexity added without evidence; changes above only.

## Judge reviews

# Judge — 94001418 Bank of Oberlin (independent judge, did not sculpt)

Evidence viewed: nomination Text extract (Section 7) and Photos contact sheet in
cache-ks1-0 (1993 northwest views of east facade/south elevation, facade detail,
c.1900 streetscape), candidate.gltf render, README/sculpt.py. Wall colour in
the render is the renderer's default for the textured wall material; materials
judged from palette/texture code. Placement checked numerically against the
NRHP point and footprint bbox.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3.5/3.5/3.0/4.0/1.5 = 3.10
Verdict: HELD
Largest discrepancy: the bank is placed at the west side of the merged block footprint (model u[-11,7.3] m) while its chamfered SE entrance corner belongs at the Penn Street (east) edge — the NRHP point sits at u=+18.1 m, about 11 m east of the modelled east facade and outside the model entirely
footprintProblem: merged

## Critique

- Massing/roof (3.5): correct documented size (60x28 ft = 18.3x8.5 m), two
  stories, 45-degree chamfered SE corner, flat roof behind the cornice, and
  the one-story west garage are all present and read correctly in the render
  (the diagonal roof shading is cap triangulation, not a pitched roof).
- Openings/bays (3.5): south four flattened-arch windows + two doors, eight
  upper arched windows, east three-panel window + door and three upper windows,
  and the chamfer entrance with window above all match Section 7 counts.
  Deductions: the eight upper south windows are evenly spaced rather than
  grouped in pairs as documented and photographed, and herringbone/sawtooth
  recessed panels and bull's-eyes are absent.
- Features (3.0): white pressed-tin stringcourses, cornice band, brackets,
  base band and entrance steps are present. The cartouche/pediment is a white
  slab sitting on the roof set back from the chamfer, not the pediment/frieze
  on the chamfer facade in the detail photo; dentils/scalloped half-circles
  and antefixes are not modelled; steps are straight, not the five
  semicircular limestone steps.
- Materials/color (4.0): red brick with white-painted pressed tin and
  limestone base is exactly the documented palette.
- Footprint fit (1.5): the chosen footprint is a 4,892 m2 merged Microsoft-ML
  strip of the whole Penn Street block (41x164 m) for a 156 m2 bank, and the
  model is anchored to its west edge. The footprint's east edge at the bank's
  latitude is near u=+27..30 m, so the east facade and chamfer entrance sit
  roughly 20 m west of the street frontage they should occupy, buried inside
  the block. Identity of the containing footprint is confident; placement
  within it is not. footprintProblem: merged.

## Regression / detail check

Window regularity: windows are regular with no overlaps; the only rhythm error
is uniform spacing where the evidence shows paired grouping. Silhouette
details checked: chamfer corner present and correct, cartouche misplaced onto
the roof plane, no signage lettering (acceptable), no chimneys/dormers in
evidence or model. No complexity added without evidence.

Fix priority: shift the modelled bank east so the east facade/chamfer sits on
the Penn Street edge of the merged footprint (near the NRHP point at
u=+18.1 m, v=-53.3 m relative to anchor), keeping the documented size; then
pair the upper south windows and move the cartouche onto the chamfer facade.

## Re-judge after stage-5 fix (independent, did not sculpt/fix)

Final scores: 3.5/4/3.5/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Footprint remains a merged whole-block strip, so placement within it (now corrected to the Penn Street edge) rests on the NRHP point/documented size rather than a bank-only outline.
footprintProblem: merged

Re-judge (independent, did not sculpt/fix): stage-5 render, nomination text/photos cache-ks1-0. Bank shifted east: facade/chamfer at street edge, NRHP point inside documented 60x28 ft volume, west garage retained; upper south windows regrouped as four pairs; cartouche now on chamfer facade; five entrance steps. Footprint fit raised to 3 for correct placement/size despite merged outline. Regression/detail: windows regular/paired, chamfer silhouette correct, no invented chimneys/dormers/signage lettering.
