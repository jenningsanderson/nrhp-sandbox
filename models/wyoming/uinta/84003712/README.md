---
nrhp_ref: '84003712'
name: Quinn, A. V., House
state: wyoming
county: Uinta
city: Evanston
address: 1049 Center St.
gers_id: 88e3aa8c-392e-4f71-a677-15fd35184385
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; merged house/porch/addition footprint; split estimated
lon: -110.96779839999999
lat: 41.26744044
eave_height_m: 6.4
total_height_m: 9.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003712.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003712.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003712
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; merged house/porch/addition footprint; split estimated
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -110.96779839999999
  lat: 41.26744044
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000050000008cde043aeebd5bc0e1e7644e3ca244408b901557f0bd5bc0749bcb683fa244408fe5b8aef3bd5bc018edf1423aa244409033a891f1bd5bc085398b2837a244408cde043aeebd5bc0e1e7644e3ca24440
  bbox:
  - -110.9679982
  - 41.2673083
  - -110.9676652
  - 41.2675601
publishable: false
---

# 84003712 - Quinn, A. V., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered (`render.png`,
render from south-east front + side (Photo 1 viewpoint)) and compared with the nomination/substitute photos.
No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**.

## Evidence

Section 7 + Photos viewed (front & side from west; rear/side with screened porch): 1883 frame Queen Anne, rectangular plan with small stucco rear addition, sandstone foundation covered with stucco, shiplap siding painted cobalt blue, tiered two-story oriel window on primary facade with 2/2 double-hung sashes, one-story enclosed porch (1930s enclosure of verandah) with flat roof and large multi-light stationary windows, entry door with sidelights/transom, two french doors to porch, two pedimented gable dormers on primary facade and six dormers total, basically hipped roof with four cross gables penetrating on three facades, asphalt shingles, two corbeled brick chimneys straddling the gables, molded bargeboards/window surrounds, elevated lot with steep concrete stair.

## Match decision

Top candidate `88e3aa8c` accepted: point-in-footprint, Overture name 'A. V. Quinn House', score 108.3, 370.4 m2. Footprint 24.9 x 16.1 m in grid coords merges house + enclosed porch + rear addition (modelled as such, split estimated from photos). Anchor unverified.

## Stages

1. Massing: two-story main house, hip roof with front/side cross gables, enclosed flat-roof porch, tiered oriel bay, rear stucco addition.
2. Openings/features: porch multi-light windows, entry, oriel windows both floors, side/rear windows, six dormers, entry steps.
3. Materials/refinement: cobalt-blue clapboard, white trim bands/corner boards, two brick chimneys. Candidate = stage 3, PENDING-JUDGE.

5. Fix round (stage-3 judge HELD, mean 2.80; `rounds/stage-5.gltf` =
   candidate, **pending-rejudge**): four cross gables penetrating a
   lowered hip on three facades (front/oriel, rear, east, west), six
   dormers reduced subordinate; rear addition reduced to a low stucco
   (cream) volume with own windows and shed roof, no longer a blank
   blue block; tiered oriel clarified (tier band, third-face windows),
   enclosed porch regular multi-light windows, entry sidelights +
   steeper stair; cobalt desaturated, white bargeboard molding on the
   front cross gable, corbelled chimney caps. Skipped: none of the
   numbered fixes; house/porch/addition split inside the merged
   footprint remains estimated.

## Palette / heights

Cobalt-blue shiplap, white trim, grey asphalt shingles. Eave 6.4 m, ridge 9.6 m, chimneys 9.8 m, porch 3.2 m.

## Gaps

- House/porch/addition split inside merged footprint estimated from photos.
- Cross-gable count modelled as two prominent + hip (text: four cross gables on three facades); dormer positions partly inferred.
- Current paint colour may differ from 1984 cobalt blue.

## Judge reviews

# Judge — 84003712 Quinn, A. V., House (Wyoming, Uinta County, stage 3)

Independent judge (not the sculptor), very critical, per SKILL.md judge loop.
Evidence: Section 7 + nomination photos viewed in the NPS cache
(`wyoming-2026-12-30/nps-cache/`; substitutes/not-digitized labelled where
applicable), README/sculpt.py read, `render.png` compared at the photo
viewpoint. Triangulation/render artifacts in the render were not counted
as geometry. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---|
| Massing / roof | 2.5 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **2.80** |

Verdict: HELD

Identity flag: MERGED FOOTPRINT — point-in-footprint/exact-name match is sound, but the 370.4 m2 outline merges house + enclosed porch + rear addition; the internal split is estimated. Anchor unverified.

## Largest discrepancy

Roof and rear massing overwhelm the Queen Anne identity in the photos: Section 7 describes a basically hipped roof with four cross gables on three facades, two pedimented front dormers (six total) and a small stucco rear addition, but the render is dominated by one vast hip slab with cross gables suppressed and by a large blank two-storey blue flat-roofed block at the rear/side. The tiered two-storey oriel and enclosed multi-light porch are present yet cramped at one end, entry/steps relationship is unclear, and cobalt shiplap is rendered as saturated royal blue with little white trim/bargeboard molding.

## Fixes (next round, in order)

1. Restore four cross gables penetrating the hip on three facades, with the prominent front cross-gable/oriel composition from Photo 1; keep six pedimented dormers subordinate to the gables.
2. Reduce the rear addition to the small stucco volume described, in stucco colour, not a blank blue two-storey block.
3. Clarify primary facade: tiered oriel with 2/2 sashes, enclosed porch with regular large multi-light stationary windows, entry with sidelights/transom, french doors, and steep concrete stair.
4. Desaturate cobalt blue, add white window surrounds/bargeboard moldings and corbelled brick chimney detail straddling gables.

## Re-judge (stage 5)

Independent judge (not the sculptor/fixer), very critical, per repo-root
SKILL.md judge loop. Evidence: README, prior JUDGE.md, sculpt.py,
render.png, and cached Section 7 / Photos (front/side, rear/side).
`candidate.gltf` verified byte-identical to `rounds/stage-5.gltf`
(sha256 b90dc8cc...). Render triangulation/shard lines were not
counted as geometry. Ship-everything/honest-quality rules apply.

Identity flag: **merged** — match identity is correct
(point-in-footprint, exact Overture name), but the 370.4 m2 outline
merges house + enclosed porch + rear addition and the internal
split is estimated from photos; anchor unverified. Flagged
separately from component quality.

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 2.90 |

Verdict: HELD

Pass-bar assessment: fails the bar (mean 2.90 < 3.5 and footprint
2.5 < 3, though no other category is < 3).

## Largest remaining discrepancy

The roof still overwhelms the Queen Anne identity: one vast dark hip
slab dominates the render, the four cross gables are barely legible
as penetrating volumes (front blue gable triangle aside, side/rear
gables do not read), and the two corbelled brick chimneys straddling
the gables are reduced to tiny dark caps at the ridge. The tiered
oriel and enclosed porch are present but their windows are oversized
dark panes without the 2/2 sash / multi-light division of the photos.

Comparison vs stage 3 (mean 2.80, HELD): **slightly improved**.
Prior fixes: (1) four cross gables on three facades, six subordinate
dormers — partly addressed in sculpt.py (four roof gables, six
dormers; two front dormers visible and subordinate) but the gables
do not read as facade-penetrating volumes in the render and the hip
was not lowered enough; (2) rear addition as small stucco volume —
addressed: low cream addition with windows at the right, no longer
a blank blue block; (3) tiered oriel, regular porch multi-light
windows, entry sidelights/transom, steep stair — partly addressed:
oriel tiers/porch rhythm/entry/stair present, but pane division and
french doors do not read; (4) desaturate cobalt, white surrounds/
bargeboard moldings, corbelled chimneys — partly addressed: blue is
less saturated and trim bands/barge molding exist, but walls still
read flat saturated blue, surrounds are thin, and chimneys are dark
accent caps rather than corbelled brick stacks.

Regression/detail check: opening regularity is acceptable in
sculpt.py (even porch bays, aligned oriel tiers, regular side/rear
bays, subordinate dormers); oversized undivided panes are a detail
shortfall, not irregular geometry, and diagonal render lines are
triangulation. Bay rhythm on the primary facade is cramped at the
oriel end vs the photo. Silhouette: dormers correct in count/kind,
chimneys too small/dark to carry the documented silhouette, cross-
gable silhouette weak; later commercial signage in the photo
(LODGE etc.) is correctly not modelled as historic fabric. East
dormer reads as a blue shard on the roof slope in the render —
geometry is a dormer in sculpt.py, but its placement/legibility
needs checking. No complexity added without evidence.

Concrete next fixes if HELD: (a) rebuild cross gables as wall-and-
roof volumes penetrating the hip on three facades (not roof-only
intersections), lower the hip further, and verify from front/side
and rear viewpoints; (b) raise chimneys as corbelled brick stacks
straddling the gables in brick colour; (c) divide oriel 2/2 sashes
and porch multi-light panes, show french doors/transom, and reduce
pane darkness/size toward the photos; (d) further desaturate cobalt
shiplap and strengthen white surrounds/bargeboard molding;
(e) evidence the house/porch/addition split inside the merged
footprint or keep footprint HELD explicit.
