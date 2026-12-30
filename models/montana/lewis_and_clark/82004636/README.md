---
nrhp_ref: '82004636'
name: Silverman, Morris, House
state: montana
county: Lewis and Clark
city: Helena
address: 412 N. Rodney St.
gers_id: 900044ba-8465-4e32-a152-5e3bde05721c
status: finished
publishable: true
held_reason: null
lon: -112.03241681428571
lat: 46.58877834285715
eave_height_m: 6.13
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004636.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004636.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004636
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.03241681428571
  lat: 46.58877834285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000e0000001327f73b14025cc0c339d9bc604b4740bff451a115025cc0d04f278f5d4b4740b46675bc13025cc0dd8d4f125c4b4740084ec7ad13025cc013bbb6b75b4b4740e48eed6b13025cc090dc9a745b4b4740e449d23513025cc09ce678605b4b4740c18af8f312025cc090dc9a745b4b47403ec3e5c212025cc013bbb6b75b4b4740afacd96f12025cc03016e1815c4b4740034f102b12025cc0482a9d595c4b4740cd2445bf11025cc000a6b1625d4b474092add3ed11025cc07d51cc8b5d4b47409e44847f11025cc0c487c89f5e4b47401327f73b14025cc0c339d9bc604b4740
  bbox:
  - -112.0325702
  - 46.5887261
  - -112.032318
  - 46.5888897
  index_anchor_offset_m: 3.96
---

# 82004636 Silverman, Morris, House — sculpting candidate (rebuild from scratch)

412 N. Rodney St., Helena. Candidate only: `models-by-gers/` and county `index.yaml` untouched.

## Evidence (index.yaml + old manual script docstring only)
- "three-storied dwelling of brick and frame construction"; "approximately thirty feet wide
  and forty feet long, and faces east"; "three-storied turret occupies the southeast corner".
- "first two stories are made of brick, while the third floor, with a steeply pitched gabled
  roof, has wooden dormers on the north, east and south sides".
- Porch across east front, around turret, halfway back on south; "pairs of thick round
  pillars and fan-shaped brackets"; fan-shaped pediment above front steps; second-floor
  porch over entry topped by third-floor porch.
- "north side has only five windows, while the east and south sides have a total of
  twenty-seven" (modeled approximately; north kept sparse).
- 1980 appearance: 1935-lost tall paneled chimneys, cresting, finials, turret ornament
  NOT restored (ca.1890 photo is an earlier epoch).
- Sources: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004636.pdf and Photos PDF.

## Materials / palette
Red brick lower two stories (brick texture), dark shingle steep roof + turret cone,
granite/cream trim, dark accent glass/porch wood. No photo textures.

## Anchor / footprint
GERS 900044ba-8465-4e32-a152-5e3bde05721c. Sculpt origin = county index.yaml anchor anchor
(-112.0324168, 46.5887783), verified. Local frame x=east/front at -31.3 deg in plan;
footprint local x[-10.85,5.08] y[-5.45,8.35] incl. porch/turret. Main block inset to
12.2x9.2 m (text 40x30 ft); porch/turret account for excess, labeled. North footprint
tail (y to 8.35) not built as mass — unexplained by evidence, flagged.

## Stages / improvements
1. Massing: brick block, steep gable, SE turret+cone, porch decks.
2. Openings/features: wrap porches, stacked entry porches, dormers N/E/S, door+steps,
   window rhythm (sparse north).
3. Refinement: granite bands, fan pediment disc, paired round pillars, turret stained-
   glass panels, lattice-base band, chimney.

## Gaps
Heights photo-estimated (cornice 7.0, ridge 10.9, turret cap 11.2; Overture 6.13 below
two brick stories). Stained glass flat panels; stick-and-ball/fan brackets simplified;
east+south window count approximate vs text 27; dormer cheeks simplified.

## Judge reviews

# JUDGE - 82004636 Silverman, Morris, House (tranche C)

Independent blind critical judge; sculptor 91207d39-e19f-4f52-9340-e82ad4bf1228.
Rubric (scored from nomination text/photos + renders + footprint/anchor registry
BEFORE reading sculptor README claims; z-buffer re-render used because the
painter-sorted iteration-3.png occludes windows/storefronts that exist in geometry):
Footprint/anchor, Massing/roof, Openings/facade, Detail/material, each /5.
Pass bar: footprint >=3, no category <3, mean >=3.5.
No overwrite: models-by-gers/ and county index.yaml untouched; sculpt.py and
candidate.gltf untouched. Judge additions only: JUDGE.md, iteration-4-judge.png,
and where noted judge_stage4.py + candidate-judge.gltf.

## Blind scores (stage 3)
Footprint 4 | Massing 3.5 | Openings 4 | Detail 3.5 | Mean 3.750
SE turret+cone, wrap/stacked porches, dormers, fan pediment read; roof reads hip-like vs steep gable, turret cap small.

## Sculptor-claim check (after blind scoring)
Claims align (30x40ft main inset, porch/turret excess, 1935-lost chimneys/cresting not restored). North footprint tail unexplained - flagged, not built.

## Stage-4 largest fix
No geometry fix; iteration-4-judge.png is z-buffer verification render. Largest residual: steep-gable read.

## Final verdict
Final scores F/M/O/D: 4 / 3.5 / 4 / 3.5 = 3.75
**PASS**
