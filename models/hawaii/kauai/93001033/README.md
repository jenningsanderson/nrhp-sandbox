---
nrhp_ref: 93001033
name: Hanapepe Town Lot No. 18
state: hawaii
county: Kauai
city: Hanapepe
address: Hanapepe Rd. W of jct. with Ko Rd.
gers_id: 94fba371-884f-46bc-9849-30ed395fdde2
status: finished
held_reason: null
lon: -159.587252125
lat: 21.9115762375
eave_height_m: 6.8
total_height_m: 6.98
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001033.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001033.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001033
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: d1450ceb-3594-4fe6-a9ee-abc3c54b365c
  judge_agent: 7278b82d-11cd-421b-bfde-cd514a4d664b
  fix_agent: 94e2b300-ae62-498e-9fdf-68c5e47cb629
  rejudge_agent: 3b1815fb-5f6e-4a86-88c1-887b8446f0c1
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -159.587252125
  lat: 21.9115762375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d4f19881caf263c02bf290ce65e93540f42911f2cbf263c0b4d59b0766e935405c7347ffcbf263c09a5bc6f253e93540cb82893fcaf263c0c37e4fac53e9354087b3113ecaf263c0937eb1ad55e9354093020b60caf263c010fcb9b255e935401e98ed54caf263c06d718dcf64e9354084013a82caf263c0146e43d664e93540d4f19881caf263c02bf290ce65e93540
  bbox:
  - -159.587402
  - 21.911433
  - -159.5871878
  - 21.9117131
publishable: true
---

# 93001033 — Hanapepe Town Lot No. 18

Hand-sculpted individually from nomination Section 7 + photos (cached NPS
PDFs; no re-fetch). `sculpt.py` is clean and standalone: no arguments, no
stage parameter, writes `candidate.gltf` beside itself, footprint embedded
via `footprint_from_wkb` about the vertex-mean anchor (never the NRHP
locator point). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement);
final script builds stage 5 exactly (candidate 132931 bytes, sha256
`c69212e42ad279683af561732c993a57572f77b8449758a241fb6fc770d42f24`, verified equal to `rounds/stage-5.gltf`). Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination photos;
renderer painter-sorting artifacts on large quads are not geometry.

## Match decision

Top candidate 94fba371, point-in-footprint, score 90.0, 624.8 m2, ~22x31 m. Accepted as the lot's building complex: nomination says the present building is an accumulation - front pool hall plus small buildings attached at the rear. The polygon is far larger than the documented 30x50 ft hall and evidently includes yard, so (stage 5) the hall is rooted in it at documented size rather than stretched to fill it. What the nomination describes is one contributing building (former pool hall / coffee shop), not multiple separate listings.

## Evidence (Section 7)

- "one story, single wall building constructed of vertical tongue and groove boards"
- "front elevation has a false front which steps back with the lot... accumulation of structures incorporating the front pool hall and small buildings attached to its rear elevation"
- "facade above the overhang is divided into two horizontal sections, the lower level approximately twice as wide as the upper. Between the two is a small horizontal overhang"
- "left portion... single door with a large four-paned window to each side. The right two-thirds... ABABA rhythm of windows and paired five paneled doors... transoms above, and all the large windows are covered with lattice"
- "interior... single open space, measuring approximately 30x50 ft"
- "side elevations... each contain two six over six windows and a slatted window"

Photos PDF p.1 viewed (front elevation, camera facing north): dark tall false front, sloped awning over sidewalk, stepped side; p.2 caption sheet. Facade detail is in shadow, so openings follow Section 7.

## Stages

1 massing: hall block + two-section false front with ledge/cornice, stepped side parapets, rear shed-roof accumulation stepping down. 2 openings/features: sidewalk awning (pent roof), left door + four-paned windows, ABABA windows/paired doors with transoms, side 6/6 + slatted windows, irregular rear openings. 3 materials/refinement: lattice screens, frieze sign band, foundation skirt, awning edge beam. 4 judge gate: HELD 3.00 (3.0/3.0/3.5/3.0/2.5) - hall/facade stretched to the 624.8 m2 footprint, about twice the documented 30 ft hall width (see JUDGE.md). 5 fix: hall shrunk to 9.5 m frontage x 15.2 m deep (30x50 ft) at the south road end, centred on the frontage, ABABA facade and awning at that scale, two-section false front with ledge/cornice kept and slatted frieze added from the photo; rear attachments remodelled as three distinct small shed-roof volumes of differing footprint/height/roof slope with gaps between them; remaining polygon area (east/west strips and yard) left open. Model plan extent now 13.5x30.9 m (awning to far shed) inside the ~22x31 m polygon.

## Palette / heights

Weathered vertical-board walls (clapboard texture, tan-grey), corrugated-metal roof/awning (grey), dark lattice/openings, cream trim. Photo is B&W; colours are inference. Eave 6.8 m, total 6.98 m.

## Gaps / inference

Footprint oversize flagged above - hall now at the documented 30x50 ft size, but its exact placement within the oversize polygon (centred on the road frontage) and the rear shed subdivisions/sizes are inferred (text: salvaged material, no regular treatment); small gaps between hall and sheds are for legibility - text says attached; false-front height from photo proportion; colours inferred from B&W photo. Pending independent re-judge of stage 5.

## Judge reviews

# Independent Judge — 93001033 Hanapepe Town Lot No. 18

- Sculptor agent: d1450ceb-3594-4fe6-a9ee-abc3c54b365c
- Judge agent: 7278b82d-11cd-421b-bfde-cd514a4d664b (independent)
- Method: Section 7 read first (text PDF p.3: one-story single-wall vertical
  boards, tall false front stepping back, two horizontal facade sections with
  ledge, awning/pent roof over sidewalk, left door + four-paned windows,
  right ABABA windows/paired five-panel doors with transoms + lattice,
  30x50 ft hall, side 6/6 + slatted windows, rear accumulation under corrugated
  shed roof); photos PDF p.1 viewed (dark false front, sloped awning, stepped
  side; p.2 caption only); candidate rendered with
  pipeline/render_gltf_png.py vs photo; footprint vs candidates.json
  (94fba371, point-in-footprint, 624.8 m2, extent 22.1x31.0 m, 8 verts);
  README read last.

## Assessment
- Massing: false-front hall at road end + lower rear shed-roof accumulation
  is the right concept, but the whole 624.8 m2 polygon is filled solid, so
  the "hall" is scaled to a ~21 m frontage — roughly double the 30 ft
  (9.1 m) hall width in Section 7 — and rear mass reads as one big roof
  field rather than small attached structures.
- Openings: ABABA rhythm, paired doors/transoms, lattice and side 6/6
  windows are modelled per text but stretched across the oversized facade;
  front openings barely legible in render.
- Features: two-section false front with ledge/cornice and sidewalk awning
  present and correctly silhouetted; stepped side parapets present.
- Materials: weathered vertical-board walls + grey corrugated metal
  roof/awning plausible; colours inferred from B&W photo (flagged).
- Footprint fit: model fills the polygon, but the polygon is far larger
  than the hall (624.8 m2 vs ~139 m2 for 30x50 ft) and likely includes yard;
  filling it distorts hall proportions instead of rooting a correctly-sized
  hall in it.

## Regression / detail check
False-front silhouette correct (tall, two-section, ledge) but too wide/low
in proportion; window regularity follows the documented ABABA pattern yet at
wrong scale; awning posts/edge present; no balcony/rounded corner applies.
Rear roof planes over-regular for salvaged-material accumulation.

Final scores: 3.0/3.0/3.5/3.0/2.5 = 3.00
Largest discrepancy: scale — hall and facade are stretched to fill a
624.8 m2 footprint instead of the documented 30x50 ft hall, so proportions
and opening rhythm are about twice too wide.
Identity: footprint identity itself is strong (point-in-footprint, score 90),
but the polygon evidently covers hall + rear accumulation + likely yard;
identity of the complex is not in doubt, its extent is.
Verdict: **HELD**
Fix instructions: shrink the hall to ~9-10 m frontage x ~15 m deep at the
road end with the ABABA facade at that scale, model rear attachments as
distinct small shed-roof volumes, and leave the remaining polygon area open
(yard) rather than filling it; keep false-front two-section ledge + awning.

## Independent re-judge — stage 5

- Re-judge agent: 3b1815fb-5f6e-4a86-88c1-887b8446f0c1 (independent; sculptor
  d1450ceb, stage-3 judge 7278b82d, stage-5 fixer 94e2b300 — none of these)
- Method: JUDGE.md/README stage-5 read; Section 7 text (one-story
  single-wall vertical boards, tall two-section false front with ledge,
  sidewalk awning, left door + four-paned windows, right ABABA windows /
  paired five-panel doors with transoms + lattice, 30x50 ft hall, side
  6/6 + slatted windows, rear accumulation under corrugated shed roof)
  and photo p.1 (dark tall false front, slatted upper band, long sloped
  awning, stepped side, two side windows) viewed; candidate (= stage-5,
  hash-identical) and stage-3 rendered with pipeline/render_gltf_png.py
  and viewed; footprint vs candidates.json (94fba371, point-in-footprint,
  score 90, 624.8 m2, extent 22.1x31.0 m). Model extent now
  13.45x30.94 m, height 6.98 m, vs stage-3 21.15x33.74 m.
- Massing 3.5: hall now at documented 9.5x15.2 m (30x50 ft) at the road
  end instead of filling the polygon; rear attachments are three distinct
  small shed-roof volumes and the rest of the polygon is open yard, as
  instructed. Deduction: the sheds are detached/gapped and offset (shed B
  reads as a separate building) where Section 7 says small buildings
  *attached* to the rear under a corrugated shed roof.
- Openings 3.5: left door + four-paned windows, ABABA windows/paired
  doors with transoms and lattice, and side 6/6 + slatted windows all
  present at hall scale; dense on the 9.5 m facade and barely legible
  under the awning in render (partly painter/shadow artifact).
- Features 4.0: two-section false front with ledge/cornice, slatted
  frieze band matching the photo, stepped side parapets, sidewalk awning
  with edge beam — signature silhouette now correctly proportioned.
- Materials 3.0: weathered board walls, grey corrugated roof/awning,
  cream trim, dark lattice plausible; walls render light tan-grey vs the
  photo's dark weathered boards, colours inferred from B&W (flagged).
- Footprint fit 3.5: hall + sheds rooted inside the oversize polygon
  with yard left open; awning protrudes past the south edge over the
  sidewalk as documented. Exact hall placement (centred on frontage) and
  shed subdivisions are inferred, not evidenced.

Re-judge scores: 3.5/3.5/4.0/3.0/3.5 = 3.50
Largest discrepancy: rear accumulation reads as detached, separately
roofed sheds with gaps (one offset east) rather than attached structures
under one corrugated shed roof; facade opening rhythm is correct but
cramped/illegible at the documented hall width.
Regression vs stage-3: none material — scale distortion fixed (extent
21.15x33.74 m to 13.45x30.94 m), slatted frieze added from photo, rear
mass broken into distinct volumes; only loss is attached continuity of
the rear sheds and facade legibility inherent to the smaller hall.
Identity: strong — point-in-footprint, score 90; polygon evidently covers
hall + rear accumulation + yard, so extent, not identity, is the doubt.
Verdict: PASS
Remaining fix: optional polish only — close/narrow the shed gaps or link
them under a shared shed-roof plane to read as attached accumulation, and
darken weathered wall tone toward the photo; no blocking fix.
