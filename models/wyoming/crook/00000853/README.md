---
nrhp_ref: 00000853
name: Entrance Station--Devils Tower National Monument
state: wyoming
county: Crook
city: Devils Tower
address: Devils Tower National Monument
gers_id: a9c63ecd-0892-46f4-8f45-617a169a3b15
status: finished
held_reason: null
lon: -104.70046372
lat: 44.58938058
eave_height_m: 2.75
total_height_m: 5.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000853.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000853.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000853
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -104.70046372
  lat: 44.58938058
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000e152df43d32c5ac049ccfd1f714b4640a5486359d52c5ac019141791724b464033e9a518d62c5ac0fcec365e704b464070f32103d42c5ac0c164f4ed6e4b4640e152df43d32c5ac049ccfd1f714b4640
  bbox:
  - -104.7005674
  - 44.5893228
  - -104.7003946
  - 44.5894338
publishable: true
---

# 00000853 - Entrance Station--Devils Tower National Monument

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

- Section 7: small rectangular one-story log building (NPS Rustic, 1941) on sandstone foundation; reverse saddle-notched logs painted brown, chinked with sapling poles; wood-shingle gable roof, central stone chimney + metal vent, overhanging eaves with exposed purlins/rafters, louvered vent under each gable end; 8x14 ft entrance porch on SE corner over flagstone entry; Z-braced front door (2-light), boarded front door (6-light), Z-braced rear door (4-light); 8-light triple windows east+south, double 8-light west, 4-light casements north; wood sashes.
- Photos 1+3 viewed: Photo 1 south elevation, porch recessed under eave near east end, separate small fee kiosk at left (not modelled - noncontributing modern); Photo 3 east gable end with triple window, porch at left (south), Devils Tower behind.

## Match decision

Top candidate `a9c63ecd` accepted: Overture name 'Entrance Station', 92.9 m2 clean 11.2 x 8.25 m rectangle 28.6 m from NRHP point, Overture height 3.28 m. Name+size+place converge; no footprint problem. Anchor unverified.

## Stages

1. Massing: 11.2 x 8.25 m log rectangle, gable roof overhang 0.55 m, central stone chimney, SE porch recess + post.
2. Openings/features: Section 7 fenestration as listed (triple S/E, double W, casements N, three doors, gable louver vents, flagstone steps).
3. Materials/refinement: sandstone foundation band, log corner notching, exposed rafter tails S/N, flagstone entry slab; brown log/clapboard texture, dark wood-shingle roof. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Brown painted logs, dark brown wood shingles, sandstone foundation/chimney, dark sash. Eave 2.75 m, ridge 4.7 m, chimney 5.35 m (photo proportion).

## Gaps

- Porch modelled as recessed dark bay + post over solid south wall, not a true cut-out.
- Chinking/sapling poles and Z-bracing approximated; metal vent pipe omitted.

## Stage 5

Stage 5 fix (2026-12-30): log fabric added -- sapling-pole chinking lines between
brown log courses with proud alternating saddle-notch corner crowns; SE porch
rebuilt as a recessed shadowed bay under the south eave with corner posts,
flagstone slab + walk and the Z-braced door visible inside (chinking stops at the
recess); larger coursed stone chimney + metal vent pipe; darker wood-shingle roof,
small dark rafter tails; triple/double/casement windows divided into 8-light
sashes with wood frames; louvered gable vents with slats; three doors differentiated
(Z-brace, boarded 6-light, rear Z-brace 4-light); sandstone foundation joints.
Render from south+east photo viewpoint. Status: **PENDING-REJUDGE**.

## Judge reviews

# Judge review — 00000853 Entrance Station--Devils Tower National Monument (Crook County, WY)

Independent judge (not the sculptor), 2026-12-30. Evidence: nomination
Section 7 continuation text and Photos 1 and 3 from the NPS cache
(`00000853-Text.pdf` / `00000853-Photos.pdf`), `render.png`,
`sculpt.py`/`README.md` read for orientation only.
Pass bar (SKILL.md): mean ≥ 3.5, no category < 3, footprint fit ≥ 3.

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.20** |

**Verdict: HELD** (mean < 3.5; features < 3).

## Identity check

Confirmed, not assumptive: Overture name "Entrance Station", clean
11.2 × 8.25 m rectangle, 28.6 m from the NRHP point; name, size and
place converge. The modern fee kiosk in Photo 1 is correctly not
modelled. Anchor unverified only. No identity flag.

## Largest discrepancy

The defining NPS Rustic fabric is absent: the walls render as flat
brown slabs with no reverse saddle-notched log courses, chopper-cut
ends, or sapling-pole chinking — the very features Section 7 and both
photos lead with — and the 8 × 14 ft SE entrance porch is a solid dark
box pasted on the south wall with a single post, not a recessed porch
over a flagstone entry. From the render the building reads as a brown
gable-roofed box with a cream chimney, not a log entrance station.

## Regression / detail check

Stage 3 only (no prior judge round). Detail defects: exposed rafter
tails render as a row of pale brackets cluttering both eaves, heavier
and lighter than the shadowed purlins/rafters in the photos; corner
notching blocks are token-sized; triple/double 8-light windows are
single black slabs with X triangulation (no sash division, no wood
sash frames); gable louver vents are plain window slabs; the central
stone chimney is small, cream "trim" coloured, and the metal vent
pipe is missing; foundation band is cream, not sandstone. The three
doors (Z-braced 2-light, boarded 6-light, rear 4-light) are
indistinguishable slabs.

## Specific fixes (next round, in order)

1. Log wall treatment: horizontal log courses with corner saddle
   notching proud at corners and light chinking lines; brown painted
   finish, not flat clapboard brown.
2. True SE porch: cut/recess the bay under the south eave, flagstone
   floor and walk, post(s) at the corner, door visible inside.
3. Stone chimney: larger, sandstone material, central on ridge, plus
   metal vent pipe; wood-shingle roof texture/colour separation from
   walls; deepen eave shadow, reduce rafter-tail contrast/size.
4. Divide triple (E/S), double (W) and casement (N) windows into
   8-light/4-light sashes with wood frames; louvered gable vents.
5. Differentiate the three doors (Z-brace, boarded 6-light, rear
   4-light); sandstone foundation colour.
6. Re-render from Photo 1 (south) and Photo 3 (east gable) viewpoints.

## Re-judge (stage 5)

Independent re-judge (not sculptor/fixer), 2026-12-30, very critical pass per
SKILL.md. Evidence: nomination Section 7 and photos viewed from NPS cache,
stage-5 render.png viewed (render artifacts — triangulation/shading — not
counted as geometry), rounds/stage-5.gltf = candidate.gltf verified.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.50** |

Verdict: PASS

Identity flag: Confirmed identity, no identity flag: Overture name 'Entrance Station', clean rectangle, name/size/place converge; modern fee kiosk correctly not modelled. Anchor unverified only.

Improved/regressed: Improved vs stage 3 (3.20 → 3.50): log courses/chinking/corner crowns, recessed SE porch, divided sashes, louver vent, stone chimney + vent pipe; no regression found. Meets pass bar exactly.

## Largest remaining discrepancy

The log fabric now reads, but as over-regular flat brown bands with bright white chinking stripes rather than round reverse saddle-notched logs with sapling-pole chinking, and the foundation is still a smooth cream band rather than sandstone. The recessed SE porch is a near-black void with the Z-braced door hard to read at its corner and a pale flagstone walk slab floating in front; the wood-shingle roof is near-black and overshadows the walls, and the stone chimney renders as a dark box with coursing barely visible.
