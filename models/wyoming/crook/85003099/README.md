---
nrhp_ref: '85003099'
name: Sundance School
state: wyoming
county: Crook
city: Sundance
address: 108 N. Fourth St.
gers_id: 321ab27e-afd3-404e-8332-27eb32503c67
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.37790062
lat: 44.40610904
eave_height_m: 8.6
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003099.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003099.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003099
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -104.37790062
  lat: 44.40610904
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000963c43dd2c185ac039735996f9334640b87c7fde2f185ac05f78ca0f0134464039ab4f8333185ac025f6bf12fe334640176b138230185ac06a317898f6334640963c43dd2c185ac039735996f9334640
  bbox:
  - -104.3781441
  - 44.405963
  - -104.3777383
  - 44.4062824
publishable: false
---

# 85003099 - Sundance School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round; no stage-4 file, judge gate scored stage 3). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-REJUDGE** (stage-4 judge HELD, mean 2.60). Nomination
Text+Photos PDFs digitized and read/viewed (cache-first, NPS pdfhost);
Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: symmetrical buff Minnelusa sandstone institutional building (1923, Link & Haire), two stories over garden-level basement; reinforced-concrete watertable as lintel for evenly spaced rectangular basement windows (nine bays front, four sides/back); grouped solid four-bay openings flanking entrance on both upper floors, shared concrete sills/lintels, repeated at back; single rectangular side bays; metal multi-pane frames, wide centre mullion front; hipped asphalt roof, brick side-wall chimney; slightly protruding entrance, gabled parapet wall with concrete cap flattened over sidelights, paired off-size half-story windows, multipane transom + double metal doors, concrete surrounds/quoined sides, decorative panel above transom, narrow sidelights, central narrow parapet opening.
- Photos 1+3 viewed: Photo 1 front (NE) with protruding gabled entrance bay right of centre, grouped windows, side elevation with single bays + fire escape (not modelled); Photo 3 rear with grouped windows, fire escape, later low addition at right (not modelled - separate candidate footprints).

## Match decision

Top candidate `321ab27e` accepted: Overture name exactly 'Sundance School', 596.8 m2 clean 29.14 x 20.36 m rectangle, 10.9 m from NRHP point, Overture height 10.07 m consistent with eave/hip. No footprint problem. Front taken as NE long facade (NRHP point east of block; entrance bay there). Anchor unverified.

## Stages

1. Massing: 29.14 x 20.36 m block, hipped roof, protruding gabled entrance bay, brick chimney.
2. Openings/features: grouped four-bay windows front+back both floors, nine front basement bays, four back/side basement bays, single side bays, sidelights, entrance doors/transom/paired half-story/grouped upper/parapet opening, steps.
3. Materials/refinement: concrete watertable + lintel bands, parapet cap, decorative panel, entrance quoins; buff sandstone texture, dark asphalt hip. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Buff sandstone, pale concrete trim, dark multi-pane sash, dark asphalt hip. Eave 8.6 m, hip ridge 10.6 m, entrance gable 11.4 m, chimney 11.8 m.

## Gaps

- Fire escapes (both photos) not modelled.
- Grouped four-bay openings modelled as single wide multi-mullion windows.

## Stage 5 fix round (2026-12-30, pending re-judge)

Largest discrepancy first: entrance bay deepened (0.87 m -> 1.37 m projection,
narrowed to 4.7 m) with the stone gable parapet wall raised clear of the hip
(peak 12.0 m), concrete coping on the parapet slopes flattened into a
horizontal cap over the sidelights, narrow parapet opening, paired off-size
half-storey windows, three-bay grouped upper window with shared sill/lintel,
decorative panel over the multipane transom, pale double doors with glazed
panes, and steps. Hip roof shallowed (ridge 10.6 -> 10.35 m, inset 9.2 m for a
longer ridge) with deep 1.0 m eaves; brick chimney moved off the front slope
to behind the entrance bay, emerging through the hip (Photo 1 position).
Grouped openings rebuilt as four regular multi-pane bays with stone piers and
a wide centre pier, shared concrete sills/lintels only as wide as each
grouping, front and back, both floors. Invented lower side bays removed
(single side bays at third-storey level only, blank stone below); front
basement nine-bay rhythm interrupted by the entrance bay, four basement bays
back and per side, under a distinct deeper concrete watertable. Per-floor
wrapping white bands and dotted quoins removed; continuous stone corner
piers on the entrance bay; sidelights now narrow stacked slits flanking the
entrance grouping. Back fire escape added (Photo 3: upper platform/door,
zigzag stair, rails); side fire escape in Photo 1 not modelled separately.
Re-rendered from the Photo 1 front viewpoint. Regression/detail check: bay
rhythm regular, no new invented openings; render X-fan outlines are the
painter renderer's triangulation, not geometry. Skipped: second small ridge
stack visible in Photo 1 (nomination text names one side-wall chimney);
random-ashlar texture is the shared stone texture, flat in the painter render.

## Judge reviews

# Judge review — 85003099 Sundance School (Crook County, WY)

Independent judge (not the sculptor), 2026-12-30. Evidence: nomination
Section 7 text and Photos 1 and 3 from the NPS cache
(`85003099-Text.pdf` / `85003099-Photos.pdf`), `render.png`,
`sculpt.py`/`README.md` read for orientation only.
Pass bar (SKILL.md): mean ≥ 3.5, no category < 3, footprint fit ≥ 3.

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 2.5 |
| Openings / bays | 2.0 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 3.5 |
| **Mean** | **2.60** |

**Verdict: HELD** (mean < 3.5; massing, openings and features < 3).

## Identity check

Confirmed, not assumptive: Overture name exactly "Sundance School",
clean 29.14 × 20.36 m rectangle, 10.9 m from the NRHP point, Overture
height consistent. Front taken as the NE long facade — that
orientation choice should be recorded as assumed until checked
against the entrance-bay position. Anchor unverified. No identity
flag beyond the orientation note.

## Largest discrepancy

The protruding gabled entrance bay — the building's identity feature,
rising as a stone gable tower through the eave in Photo 1 with paired
half-storey windows, grouped upper window, sidelights, decorative
panel and narrow parapet opening — is suppressed to a shallow
0.87 m projection whose gable is swallowed by an oversized dark
hipped roof. In the render the front is the far/right face, the
entrance barely reads, the hip dominates the massing, and the brick
side-wall chimney sits on the front roof slope instead of against a
side wall behind the entrance bay as photographed.

## Regression / detail check

Stage 3 only (no prior judge round). Detail defects: grouped four-bay
openings are single 6.8 m black slabs with no mullions, wide centre
mullion, or shared concrete sills/lintels — regularity/bay rhythm
lost; single side bays are modelled on both upper floors, but
Section 7 and Photo 1 show single bays at the third-storey level
with largely blank stone below; nine front basement bays run behind
the entrance bay; sidelights are full-height slabs; entrance quoins
render as a column of pale dots; invented white lintel bands wrap
every floor, while the one documented reinforced-concrete watertable
is not distinguished; fire escapes in both photos omitted; random
ashlar buff sandstone is flat tan; eave overhang is far shallower
than the deep shadowed eaves in the photos.

## Specific fixes (next round, in order)

1. Entrance bay: deepen projection, raise the gabled parapet wall
   clear of the hip with concrete cap flattened over sidelights,
   narrow parapet opening, paired off-size half-storey windows,
   decorative panel over the multipane transom, double doors, steps.
2. Hip roof: shallower pitch, deep eaves, ridge proportion per
   Photo 3; move chimney to the side wall in brick.
3. Grouped openings as four bays with metal multi-pane frames, wide
   centre mullion on the front, shared concrete sills/lintels, front
   and back, both floors.
4. Remove invented lower side bays; single side bays at upper level
   only; basement bays 9 front (interrupted by entrance) / 4 sides
   and back, under a distinct concrete watertable.
5. Remove per-floor white bands and dot quoins; quoined entrance
   surrounds in stone/concrete; buff random-ashlar material.
6. Add or explicitly flag the fire escapes; re-render from the
   Photo 1 front viewpoint, not the rear/side aerial.

## Re-judge (stage 5)

Independent re-judge (not sculptor/fixer), 2026-12-30. Evidence: Section 7, Photos 1 and 3, stage-5 `render.png` (Photo 1 viewpoint); painter triangulation/X-fans disregarded as render artifacts, not geometry. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 3.5 |
| **Mean** | **3.10** |

Verdict: HELD

## Largest remaining discrepancy

The entrance bay now projects and its gable clears the hip, and the grouped openings are regular four-bay units with shared sills/lintels, but the identity tower is still far too timid: in Photo 1 the steep stone gable rises well above the eave as a dominant vertical bay with a tall brick side-wall chimney beside it, whereas the model shows a small shallow triangle barely breaking a still-oversized dark hip, with the chimney effectively hidden behind it. The grouped windows are also too tall and narrow against the broader, more horizontal classroom glazing in the photos, the watertable reads as a protruding awning ledge, the side fire escape is absent, and the buff random-ashlar sandstone remains flat tan with no coursing.

Identity flag: confirmed named match; NE front orientation still assumed and anchor unverified — no identity change. Improved vs stage 3 (2.60 -> 3.10); no regression found — bay rhythm is regular and invented lower side bays/white bands are gone.
