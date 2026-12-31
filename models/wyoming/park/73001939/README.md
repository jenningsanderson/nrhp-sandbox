---
nrhp_ref: '73001939'
name: T E Ranch Headquarters
state: wyoming
county: Park
city: Cody
address: 30 mi. SW of Cody on South Fork Rd.
gers_id: 36542957-9aeb-479e-a8d5-8bc41f5fc194
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; plan centred inside too-big named outline 138m from NRHP locale
  point, inset inferred
footprint_problem: too-big
footprint_evidence: named candidate 36542957 'T E Ranch Headquarters' (138.2 m from
  NRHP point, 254.6 m2, bbox 25.4x19.2 m, OSM residential/house) centroid (-109.49175,
  44.28139) matches published NRHP coordinates 44.28139,-109.49167 and its SW-NE offset-wing
  zigzag matches the documented plan, but the outline is oversize against the documented
  >60x20 ft core plus offset wings
lon: -109.4917446
lat: 44.2814072
eave_height_m: 2.9
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001939.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001939.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001939
sculpt: sculpt.py
anchor:
  lon: -109.4917446
  lat: 44.2814072
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 0103000000010000000f000000b72ae4a5765f5bc0152aee2e0624464040c6376f775f5bc0c1c93670072446405d948f93785f5bc0740415fa052446400fdda282795f5bc0fc85c3770724464068dd50427a5f5bc0a340fa810624464051700c5c795f5bc069b8b71105244640c23f5bbd795f5bc05df69095042446407aa466b47a5f5bc03271ab2006244640d3d226987b5f5bc075c295fd0424464045944094795f5bc05e5e25c40124464010fae307785f5bc01c21a8bf03244640db8afd65775f5bc076e272bc022446408e4f125c765f5bc081b80611042446407621b138775f5bc0d987067305244640b72ae4a5765f5bc0152aee2e06244640
  bbox:
  - -109.4919186
  - 44.2813039
  - -109.4915991
  - 44.2814779
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; plan centred inside too-big named outline 138m from NRHP
    locale point, inset inferred
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001939 - T E Ranch Headquarters

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, cmp-verified; `rounds/stage-1..3.gltf` unchanged). Rendered with `pipeline/manual/render_fit.py` (`render.png` SE/front, `render-nw.png` NW/back) and visually compared with the nomination front and c.1915 NE-end photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-REJUDGE** after stage-5 fix (judge HELD stage 3, mean 3.20), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed (front/SE view with screened porch wing, multi-pane windows and two roof cupolas; c.1915 view from south of the NE end, Buffalo Bill between two riders, white picket fence). Low one-story multi-room white-painted log ranch house, saddle-V-notched log corners, length paralleling the river SW-NE; central core somewhat more than 60 ft long by 18-20 ft wide, broad gently sloped gables with ridge only slightly above one-story walls; ~20 ft wide wing protruding ~15 ft on the SE (front) side nearer the NE end, similar wing on the NW (back) side nearer the SW end; two shallow open front porches flanking the front wing, later extended to the wing protrusion and screened in with vines over them; two roof cupolas for light/ventilation. Lawn, cottonwoods and picket fence are site features, not modelled.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[73001939] named candidate 36542957-9aeb-479e-a8d5-8bc41f5fc194 v1 "T E Ranch Headquarters" (OpenStreetMap, residential/house, 254.6 m2) is 138.2 m from the NRHP point, but its centroid (-109.491752, 44.281394) matches the published NRHP coordinates 44.28139,-109.49167, its SW-NE axis and offset-wing zigzag match the documented plan, and the nearer candidates (d2544062, 1de82074, 3d8964df) are ranch outbuildings south of the house; the NRHP point is a locale point west of the house. Identity is firm by name/coordinates/plan, but the outline (bbox 25.4x19.2 m) is oversize against the documented core+wings, including screened porches and tracing slack, hence footprintProblem: `too-big` (single value). The documented dimensions (18x6 m core, offset front/back wings, screened front porches) are sculpted centred inside the outline in a 28-degree SW-NE frame. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: low core with shallow gable, offset front (NE) and back (SW) wings, screened front porch decks/roofs flanking the front wing. 2 Openings/features: front-wing multi-pane windows and side door, core front doors/windows behind screens, framed screen panels with posts, NE/SW gable-end windows/door, back windows and wing door, two cupolas with windows and pyramid caps, small chimneys. 3 Materials: white log-end corner stacks, eave trim, foundation bands, wing gable trim. Render (SE/front) viewed and iterated once (white-painted log palette lightened, screen panels narrowed/lightened): long low profile, screened porches, front wing and cupolas read against the nomination photos; clapboard texture carries the white log colour (shaded faces read grey in the renderer).

## Stage 5 fix (judge HELD 3.20)

Screens rebuilt pale and subdivided: trim screen panels over a white
log knee wall, stout posts, sill/mid/head rails, real gaps between
panels so the set-back core doors/windows read behind them. White log
palette raised to near-white (texture carries the colour) with
geometric log-course bands and taller alternating notched log-end
corner stacks; roof tone softened and overhangs trimmed with a pale
eave fascia; cupolas enlarged (1.9 m wide, window bands on all four
faces, trim cornice, wider pyramid caps, 5.6 m). NW/back render added
(`render-nw.png`) showing the back offset wing and rear openings.
footprintProblem remains `too-big`; documented plan still centred
inside the oversize outline, inset inferred not surveyed, anchor
unverified.

## Palette / heights

White-painted log walls (clapboard texture, near-white), softened
warm-grey shallow roofs, white trim, pale screens, green-grey sash.
Heights photo-estimated: eave 2.9 m, ridge 4.15 m, cupolas 5.6 m.

## Gaps / unmodelled complex members

Other ranch complex members (barns/outbuildings south of the house) unmodelled; picket fence, lawn, trees and antler piles are site features, not modelled; vines over the screened porches not modelled; exact inset of the documented plan inside the oversize outline is inferred, not surveyed. No Mapillary needed; NPS photos were sufficient.

## Judge reviews

# Judge review — 73001939 T E Ranch Headquarters

Independent judge: a separate agent who did not sculpt this model.
Judged critically against the nomination evidence recorded in README.md
(Section 7 + photos, NPS links therein), sculpt.py, and render.png
(SE/front view).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule: HELD means below the bar and needing another fix
round, not withheld from shipping.
Verified: candidate.gltf == rounds/stage-3.gltf (cmp identical,
md5 ded6a8aaa141980907e77ea301c3c4d0).

## Evidence / identity

Evidence: low one-story white-painted log ranch house, saddle-V-notched
corners, SW–NE axis paralleling the river; central core somewhat more
than 60 ft by 18–20 ft, broad gently sloped gables with ridge only
slightly above the walls; ~20 ft wing protruding ~15 ft on the SE front
nearer the NE end, similar wing on the NW back nearer the SW end; two
shallow screened front porches flanking the front wing; two roof
cupolas. Fence/lawn/trees are site features, correctly unmodelled.

Identity: FIRM by name/coordinates/plan — named candidate
36542957-9aeb-479e-a8d5-8bc41f5fc194 "T E Ranch Headquarters" centroid
matches published NRHP coordinates 44.28139,-109.49167 and its
offset-wing zigzag matches the documented plan; nearer candidates are
ranch outbuildings and the NRHP point 138 m west is a locale point.
Anchor is the footprint ring vertex-mean, unverified.

footprintProblem: `too-big` (single value) — the 254.6 m2 outline
(bbox 25.4x19.2 m) is oversize against the documented core + offset
wings, including screened porches and tracing slack. The documented
dimensions (18x6 m core, offset wings, screened porches) are sculpted
centred inside it in a 28-degree SW–NE frame; the exact inset is
inferred, not surveyed.

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.5 |
| Materials / color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **3.20** |

**Verdict: HELD** (mean < 3.5; ships anyway under ship-everything, with
this verdict recorded honestly).

The long low profile, offset front wing, screened porches and two
cupolas read in the SE render, and the model extent (~22.9x18.6 m)
roots reasonably inside the oversize outline. Deductions: the screened
porches render as a continuous dark glass curtain wall — panels too
dark, tall and uniform, with the core doors/windows behind them
illegible — so the front reads more like a glazed pavilion than a
white log house with screened porches; the white-painted log walls read
grey/taupe in the render and the broad dark roof dominates the low
walls more than in the nomination photos; cupolas are present but small
and their window/cap detail is barely legible.

## Largest remaining discrepancy

Front-elevation character: the defining white-painted log wall +
light screened-porch combination does not read — dark screen panels and
an over-dominant dark roof slab overwhelm the pale walls, so the model
loses the bright, low, white ranch-house identity that the nomination
photos show, even though the plan/massing underneath is substantially
right.

## Specific fixes for next round

1. Screens: lighten and subdivide the screen panels (paler mesh tone,
   clear posts/rails, visible setback from the core wall) so core
   doors/windows read behind them and the porches stop reading as
   curtain-wall glazing.
2. Materials: ensure white-painted log reads white on sunlit faces
   (check wall factor/texture against the render, not only the code),
   with visible log courses/notched corners; soften the roof tone or
   eave thickness so the shallow gables sit lighter over the walls.
3. Cupolas: enlarge slightly to photo proportion with legible window
   bands and pyramid caps.
4. Footprint: verify the centred inset against photo/parcel evidence
   or a tighter latest-Overture outline; record the inset basis rather
   than leaving it inferred — do not stretch the house to fill slack.
5. Re-render SE plus a NW/back view to judge the back offset wing and
   rear openings, which this render cannot verify.

Judge did not edit sculpt.py or README.md; only this JUDGE.md was created.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/fix); only this section appended.
Completeness verified honestly: `candidate.gltf` == `rounds/stage-5.gltf`
(md5 `0890cef33d93ef9985fa8b281b337f69`, differs from stage 3),
README has a Stage 5 fix section and pending-rejudge status, and
`render.png` (SE/front) + `render-nw.png` (NW/back) are present and viewed.
Evidence: low one-story white-painted log house, >60x18-20 ft core,
offset SE-front (NE) and NW-back (SW) wings, screened front porches,
two cupolas. Identity FIRM by named candidate
`36542957-9aeb-479e-a8d5-8bc41f5fc194`, centroid matching published
coordinates and offset-wing plan; NRHP point is a locale point 138 m west.
footprintProblem: `too-big` — 254.6 m2 outline oversize vs documented
core+wings incl. porches/tracing slack; documented plan centred inside,
inset inferred not surveyed, anchor unverified.
Bar: mean >= 3.5, no category < 3, footprint fit >= 3; ship-everything
(HELD ships, recorded honestly).

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 3.5 | 3.0 | 3.0 | 3.30 | **HELD** |

Screens are now pale, subdivided posts/rails over a knee wall and no
longer a dark curtain wall; cupolas are enlarged with legible window
bands/caps; the NW render verifies the back offset wing, rear windows
and near-white log courses/notched corners. Regression check: no
regression vs stage 3 — screens, cupolas and back elevation all improved.
Still docked: the SE/front elevation (the nomination-photo view) still
reads taupe/grey rather than white log, core doors/windows behind the
screens remain barely legible, and the broad brown roof still dominates
the low walls; footprint inset remains inferred inside the too-big outline.

## Largest remaining discrepancy

Front-elevation identity: from the SE the house still reads as a grey
low block under a dominant brown roof, not the bright white-painted log
ranch house of the photos — the whiteness only reads on the NW/back view.
