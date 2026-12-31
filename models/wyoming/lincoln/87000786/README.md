---
nrhp_ref: '87000786'
name: US Post Office--Kemmerer Main
state: wyoming
county: Lincoln
city: Kemmerer
address: Sapphire Ave. and Cedar St.
gers_id: 42de4bad-b862-4fbe-bbdc-aa09ea15ac42
status: finished
held_reason: null
lon: -110.5391939
lat: 41.794355350000004
eave_height_m: 9.5
total_height_m: 10.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000786.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000786.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000786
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
  lon: -110.5391939
  lat: 41.794355350000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000547424977fa25bc0780f2b37ace54440d607ed3081a25bc0db94e12eb1e544409ee51eb784a25bc09b971ea8aee544401c52561d83a25bc0381268b0a9e54440547424977fa25bc0780f2b37ace54440
  bbox:
  - -110.5393503
  - 41.794241
  - -110.5390375
  - 41.7944697
publishable: true
---

# 87000786 - US Post Office--Kemmerer Main

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**.

## Evidence (nomination Section 7 read; photos viewed)

1936 two-story red-brick neoclassical post office on raised reinforced-concrete basement, flat built-up roof, symmetrical 5-bay north facade, centred entry with sandstone Gibbs surround approached by 11 concrete steps, flanking Palladian/semicircular-arched windows, 5 flat-arched second-floor windows, brick corner quoins, sandstone belt course/water table, sandstone entablature + projecting cornice, solid brick parapet with sandstone coping, flowered festoons, 1942 entry porch NW corner. Photos: arched 1st-floor windows with panels below, inscription frieze, side elevation 4 arched + 4 flat windows, small NW porch.

## Match decision

Top candidate accepted: Overture name United States Post Office, 0.8 m from NRHP point, 19.8x18.8 m / 372 m2, height 6.33 m in Overture (understates 2-story+basement); plan matches 5-bay facade proportion in photos. Anchor unverified.

## Stages

1. Massing: principal volumes/roof forms from Section 7 dimensions and footprint outline.
2. Openings/features: documented doors/windows/bays and identity features.
3. Materials/refinement: bands, foundation/plinth, steps, trim details. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Red brick, sandstone trim/entablature/coping, dark openings, flat tar roof. Basement to 1.3 m, 1st floor arches to 5.4 m, 2nd floor to 8.6 m, entablature 9.5 m, parapet coping 10.35 m (photo proportion).

## Gaps

- Heights without documented values are photo-proportion estimates, labelled above.
- Anchor unverified; footprint-fit evidence in Match decision for coordinator index/footprintProblem handling.

## Stage 5

Stage 5 fix (2026-12-30): render re-shot from the north-front photo viewpoint
(stage 3 showed the rear). True Palladian bays (central arched light, narrow
sidelights, panel below) on front/sides/rear; Gibbs surround with rusticated jamb
blocks, keystone and triangular pediment; double doors with 6-light panels and
transom; 11 concrete steps with landing and balustrade rails; flush alternating
quoins; deeper entablature/cornice, inscription frieze with letter ticks, festoon
relief panels; basement windows on front/sides/rear with concrete-grey basement;
invented rear loading door removed; 1942 NW porch rebuilt as a recessed bay with
flat roof on posts, only roof/posts projecting past the footprint line.
Status: **PENDING-REJUDGE**.

## Judge reviews

# Judge review — 87000786 US Post Office--Kemmerer Main (Lincoln County, WY)

Independent judge (not the sculptor), 2026-12-30. Evidence: nomination
Section 7 text and photos from the NPS cache
(`87000786-Text.pdf` / `87000786-Photos.pdf`, photo sheet viewed),
`render.png`, `sculpt.py`/`README.md` read for orientation only.
Pass bar (SKILL.md): mean ≥ 3.5, no category < 3, footprint fit ≥ 3.
Ship everything with quality noted; below-bar triggers a fix round.

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 2.5 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.10** |

**Verdict: HELD** (mean < 3.5; openings and features < 3).

## Identity check

Confirmed, not assumptive: Overture name "United States Post Office",
0.8 m from the NRHP point, 19.8 × 18.8 m. Anchor unverified only.
No identity flag.

## Largest discrepancy

The identity facade is not what the render shows, and where it can be
checked it is simplified past recognition: `render.png` is a rear/side
aerial, so the symmetrical 5-bay north front — centred Gibbs-surround
entry, 11 steps, flanking Palladian windows, inscription frieze — is
on the far side. In the model itself the Palladian bays are plain
arched slabs (no sidelights, no panel below as in the photos), the
entry pediment is a plan-prism cap rather than a triangular pediment
over the Gibbs surround, the stair is 7 steps not 11 with no wrought
iron balustrade, and the flowered festoons are two blank trim boxes.
The rear elevation shown in the render invents a centred loading door
and five upper windows with a blank first floor, while the photos show
basement windows on the side elevations that the model omits entirely.

## Regression / detail check

Stage 3 only (no prior judge round). Detail defects: corner quoins
protrude as stacked blocks reading like log notching, far heavier than
the flush brick quoins in the photos; openings render as black slabs
with X triangulation, so arch profiles and sash regularity cannot be
verified; entablature/parapet bands are thin and the raised basement
is a full-height cream band, much paler and more prominent than the
concrete basement/water table in the photos. Complexity (quoins,
festoon boxes) was added without matching the evidence.

## Specific fixes (next round, in order)

1. Re-render from the north-front photo viewpoint; judge the front,
   not the rear.
2. Build true Palladian bays: central arched light + narrow sidelights
   + panel below, sandstone surround; Gibbs entry with rusticated
   jambs, triangular pediment, double doors with 6-light panels.
3. 11 concrete steps with landings and side balustrade rails; entry
   threshold at raised-basement level.
4. Flush/alternating brick quoins; deepen sandstone entablature +
   projecting cornice; inscription frieze band; festoon relief panels
   between second-floor windows.
5. Add basement windows (side/rear per photos); remove or evidence
   the invented rear loading door and blank rear first floor.
6. Tone basement to concrete grey, keep sandstone trim warm; fix
   opening geometry so arches/sashes read without X artifacts.
7. Model the 1942 NW entry porch as the small flat-roofed porch in
   the photos, inside/against the footprint, not a plain wall box
   projecting beyond it.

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

Identity flag: Confirmed identity, no identity flag: Overture name 'United States Post Office', 0.8 m from NRHP point. Anchor unverified only.

Improved/regressed: Improved vs stage 3 (3.10 → 3.50): north-front render, true Palladian bays, Gibbs pediment, 11 steps, basement windows, invented rear door removed; no regression found. Meets pass bar exactly.

## Largest remaining discrepancy

Materials and fine detail remain crude: the raised basement is now an overly dark grey band (photos show paler concrete/brick with a sandstone water table), brick is uniform saturated red, festoon reliefs read as blank cream plaques and the inscription frieze as a dotted band, and the Gibbs surround is a plain oversized cream frame with chunky black-and-white door panels and no clearly reading balustrade. Upper-floor windows are taller/blacker than the small flat-arched windows in the photos, and the flat roof is a featureless dark slab dominating the aerial render (viewpoint, not geometry, in part).
