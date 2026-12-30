---
nrhp_ref: '93001473'
name: Halone, Alex, House
state: wyoming
county: Hot Springs
city: Thermopolis
address: 204 Amoretti St.
gers_id: ad926c50-f704-452a-a78b-d2da3a496c55
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; complex: contributing garage/barn/sauna outside matched footprint,
  not modelled'
lon: -108.20537222
lat: 43.64178114
eave_height_m: 5.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001473.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001473.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001473
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; complex: contributing garage/barn/sauna outside matched
    footprint, not modelled'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.20537222
  lat: 43.64178114
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000006000000a04e7974230d5bc09837e22428d2454082d0d5b1250d5bc09232f32e28d24540930db5b7250d5bc0f903d48a25d24540b16b7bbb250d5bc01723b7cb23d24540d0e91e7e230d5bc01d28a6c123d24540a04e7974230d5bc09837e22428d24540
  bbox:
  - -108.205428
  - 43.6417162
  - -108.205289
  - 43.6418513
publishable: false
---

# 93001473 - Halone, Alex, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**. Nomination
Text+Photos PDFs digitized and read/viewed (cache-first, NPS pdfhost);
Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: two-story rock-faced ashlar sandstone house 27'6" x 27'6"
  (1909-10, Finnish stonemason Alex Halone), hipped wood-shake roof,
  projecting eaves/exposed rafters, centred hipped south dormer over upper
  double glass doors; travertine south porch by 1928 (jack-arch door,
  sidelights, casements, granite planters); east side paired/small
  double-hung windows with long sandstone surrounds, unusual
  three-material chimney (flagstone first floor, second-story balcony
  under a hipped cover, pink-granite/tapered upper flue); rear second
  story in wood shingles under a gable roof, east river-rock porch with
  enclosed window-bank porch above, north doors/windows; rough west side.
  Complex also includes travertine garage west of the facade, barn/garage,
  log sauna (1946-51) and yard structures.
- Photos 1,3,5,7 viewed: south porch/upper doors/dormer, garage west,
  east chimney/balcony stack and enclosed porch.

## Match decision

**Explicit rejection + reassignment.** Top candidates `420aafe5`
(350.9 m2, score 30.4) and `64a94994` (429.4 m2, score 29.4), ~10 m from
the NRHP point, are rejected as the wrong identity - far larger than the
8.4 m-square house and unnamed. Candidate `ad926c50` named 'Alex Halone
House' (164.3 m2, score 17.6, 160.6 m from the NRHP point) is accepted:
published coordinates 43.64167, -108.20528 lie ~14 m from its centroid
(43.64178, -108.20536), so the NRHP point is ~160 m NE of the house.
Footprint 11.2 x 14.9 m fits house + south porch + east chimney/porch +
rear addition. Garage/sauna/outbuildings lie outside this footprint and
are not modelled (complex flagged). Anchor unverified.

## Stages

1. Massing: square two-story stone house, hipped shake roof, south porch,
   rear gabled addition, east chimney/balcony stack, south dormer.
2. Openings/features: porch door/casements, upper double doors, east,
   rear-porch, north and west windows/doors, steps.
3. Materials/refinement: eave bands, stone lintels, porch jack arch,
   granite planters, balcony cover/rail, chimney bands; ashlar stone
   texture. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Tan-grey ashlar sandstone, travertine/flagstone porch and chimney (same
stone family), pale trim, dark sash, brown-grey wood-shake roofs. Eave
5.6 m, hipped roof 7.4 m, chimney 9.2 m (photo proportion; Overture height
5.86 m); porch 3.0 m, rear addition 5.4/7.0 m.

## Gaps

- Garage, barn/garage, sauna and yard structures not modelled (outside
  matched footprint); rear-addition roof direction and west openings
  approximated from text; stone-type variation (river rock, granite,
  travertine) shown as one stone family.
- Heights from photo proportion, not surveyed.

## Stage 5 fix round (2026-12-30, pending-rejudge)

Judge (stage 3): mean 2.8 HELD; largest discrepancy
openings/materials legibility (ashlar triangulated, oversized black
bowtie openings, 3.2 m window-bank slab, smooth pale chimney),
roof merging house hip with rear gable.
Fixes: fine panelization (2.4 -> 0.5 m) for continuous ashlar and
regular openings; casement banks, east paired windows and enclosed
window-bank subdivided, long sandstone surrounds added east;
square house hip shallower (7.4 -> 7.05 m) with projecting eaves
and exposed rafter tails, separated from the rear addition
(shingled upper walls, gable ridge 7.0 -> 6.75 m); south dormer
shrunk/centred; east chimney rebuilt in three materials --
flagstone base, open balcony (floor, posts, rails on three sides,
hipped pyramid cover), truly tapered pink-granite flue in stacked
steps; travertine porch, river-rock east lower porch and granite
planters differentiated; pale eave bands removed; west invented
rhythm reduced (3 -> 2 bays/floor). Regression/detail check:
openings regular/subdivided, no new invented detail.
Skipped: west/rear opening verification beyond photos 1/5/7
(judge fix 4) -- positions remain approximate; garage/sauna/
outbuildings still unmodelled (outside footprint, flagged).
Candidate = `rounds/stage-5.gltf`, status **PENDING-REJUDGE**.

## Judge reviews

# Judge — 93001473 Halone, Alex, House (Hot Springs)

Independent judge (not the sculptor), 2026-12-30. Evidence: nomination
Section 7 and Photos 1–10 in the NPS cache, README, sculpt.py,
render.png, rounds/stage-1–3.gltf presence. Pass bar: mean ≥3.5, no
category <3, Footprint ≥3.

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 2.5 |
| Footprint | 3.5 |
| **Mean** | **2.8** |

Verdict: HELD

Identity: reassignment to the named 'Alex Halone House' footprint is
convincing (published coords ~14 m from centroid; larger unnamed
candidates rightly rejected) and house+porch+chimney+rear addition fit
it; garage/sauna/outbuildings correctly flagged as unmodelled complex.
Identity is not the problem — execution is.

Largest discrepancy: openings/materials legibility — the ashlar stone
house reads as flat tan panels triangulated with cream shards, and its
defining openings (porch casements, upper double glass doors, east
paired windows, enclosed window-bank porch) are oversized black
bowties; the east window-bank is a single 3.2 m black slab and the
three-material chimney is a smooth pale block, not flagstone base /
balcony / tapered pink-granite flue.

Regression/detail check: stage-3 panelization/texture is a clear
regression — regular double-hung/casement rectangles became irregular
overlapping black-and-white shapes. Roof is too deep/steep and merges
house hip with rear gable into one long mass, losing the square
27'6" house + distinct rear addition; south dormer and porch cap are
crude slabs; balcony cover is a flat slab at flue base, rail barely
visible; projecting eaves/exposed rafters absent.

Fixes:
1. Fix panelization/texture first: continuous rock-faced ashlar,
   clean regular openings with long sandstone surrounds, subdivided
   casement/window-bank glazing, no bowties or cream triangles.
2. Separate the square hipped house (shallower pitch, projecting
   eaves) from the shingled rear gabled addition; shrink/centre the
   south hipped dormer over the upper double doors.
3. Rebuild the east chimney stack in its three materials with a truly
   tapered upper flue, hipped balcony cover and legible rail.
4. Differentiate travertine porch, river-rock east porch and granite
   planters from the main ashlar; verify west/rear openings from
   photos rather than the current regular invented rhythm.

## Re-judge (stage 5)

Independent re-judge (not sculptor/fixer), 2026-12-30. Evidence: Section 7, Photos 1, 3 and 5, stage-5 `render.png`; painter triangulation/X-fans disregarded as render artifacts, not geometry. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 2.5 |
| Footprint fit | 3.5 |
| **Mean** | **2.90** |

Verdict: HELD

## Largest remaining discrepancy

Openings are now regular and subdivided and the house hip is separated from the rear gable, but the building's signature east chimney stack still fails at scale: Photo 5 shows a massive flagstone base carrying an open balcony under a broad hipped cover, topped by a tall, thick tapered pink-granite flue towering over the roof, whereas the model has a blank tan base box, a small flat pyramid cover, and a thin short flue stub. The south dormer is tiny and sunk, the upper double glass doors do not read, the travertine porch is a plain slab-roofed box with black planter blocks, and rock-faced ashlar / river rock / travertine / granite all collapse into flat tan-brown with no stone character.

Identity flag: reassignment to the named 'Alex Halone House' footprint remains convincing; garage/sauna/outbuildings correctly flagged unmodelled, anchor unverified. Improved vs stage 3 (2.80 -> 2.90) only marginally; no regression in opening regularity, but the chimney/material fixes did not achieve legibility.
