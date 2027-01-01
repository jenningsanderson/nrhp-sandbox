---
nrhp_ref: '04001350'
name: Wishard, Henry, House
state: iowa
county: Davis
city: Bloomfield
address: 406 W. Jefferson St.
gers_id: 2e7bee93-cce3-443d-a7c4-fa759266dc24
status: held
held_reason: "Half-hex turret with red-tile pediment tympanum, wrap porch/balcony/columns/steps, crown chimney with pots, buff brick and pyramidal tile hip all legible. Held on fit only: porch/turret/porte-cochere projections extend beyond main-block-only rectangle."
footprint_problem: too-small
lon: -92.41988750
lat: 40.75153000
eave_height_m: 7.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001350.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001350.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001350
quality:
  verdict: HELD
  mean: 3.40
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: too-small
  held_reason: "Half-hex turret with red-tile pediment tympanum, wrap porch/balcony/columns/steps, crown chimney with pots, buff brick and pyramidal tile hip all legible. Held on fit only: porch/turret/porte-cochere projections extend beyond main-block-only rectangle."
  review_status: "independent re-judge stage 5 (did not sculpt/fix), 2026-12-31; see Independent Re-Judge section"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.41988750
  lat: 40.75153000
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000001c261aa4e01a57c094bda59c2f604440ca198a3bde1a57c094bda59c2f604440ca198a3bde1a57c0eb387ea8346044401c261aa4e01a57c0eb387ea8346044401c261aa4e01a57c094bda59c2f604440
  bbox: [-92.419961, 40.751453, -92.419814, 40.751607]
publishable: false
---

# 04001350 - Wishard, Henry, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script, FOOTPRINTS with gersId/version/outline,
anchor = footprint ring vertex-mean). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here (only this building directory).
Status: **held pending re-judge** — stage-5 candidate built per JUDGE.md; stage-3 judge scores in front matter unchanged, no new scores fabricated.
Nomination Text+Photos PDFs digitized, read/viewed (NPS pdfhost, paced fetch,
cache in iowa-2026-12-31/nps-cache); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1908 Queen Anne/late Victorian, buff iron-infused brick, hand-chipped limestone foundation + water table, jack arches + rusticated limestone sills, pyramidal hipped clay-tile roof, large interior brick crown chimney centre, south front half-hexagonal turret with six windows (three per story, leaded transoms) crowned by front-gable pediment with red tile tympanum, wrap-around porch east two-thirds of front + east side (614sqft, shed roof/balcony above, seven Doric columns on limestone pedestals, brick rail, six limestone steps), east back porch, west hipped porte-cochere on two Doric columns, eight west windows, darker-brick quoining. Photo confirms turret west front, porch east, balcony rail, hip roof, chimney.

## Match decision / footprintProblem

Top candidate 2e7bee93 (score 38.0, dist 2.0m, 212m2) is plain 12.4x17.0m rectangle covering main block only; porch/turret/porte-cochere projections absent: footprintProblem too-small; documented projections modelled around rectangle, porte-cochere extends west beyond footprint.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced above.
2. Openings/features: regular doors/windows/arches at nomination/photo counts.
3. Materials/refinement: foundation/bands/cornice/trim, palette below. Candidate was stage 3, judged HELD (see JUDGE.md).
5. Fix round per JUDGE.md (HELD 3.20, footprint too-small): front-gable pediment over half-hex turret as south gable triangle with red-tile tympanum proud of hip (replacing pyramid token), solid brick porch rail with limestone coping and step gap (south+east), balcony rail strengthened (dense balusters, solid top/bottom rails), crown chimney enlarged to 1.95m with four pots (total 11.6m), porte-cochere verified with entablature, pedestals and larger Doric columns, quoining darkened. Candidate = stage 5, HELD pending re-judge; judge scores above are stage-3, unchanged.

## Palette / heights

Wall [0.74, 0.6, 0.42, 1], roof [0.48, 0.26, 0.2, 1], accent [0.24, 0.3, 0.36, 1], texture brick.
Eave 7.6 m, total 11.0 m (nomination dimensions where given, else photo proportion / Overture height).

## Gaps

- Garage (contributing, detached) not modelled - one building only; leaded transoms token; irregular plan regularised to rectangle + turret/porch.
- Independent re-judge of stage 5 owed; regression/detail pass to be done by judge against nomination/photos.

## Independent Re-Judge — stage 5

Independent judge (did not sculpt/fix), 2026-12-31. Verified `candidate.gltf`
is byte-identical to `rounds/stage-5.gltf`; `render.png` is newer than
stage 5 (not stale), with opposite-view renders checked where the documented
front faces away. Scored against nomination evidence in this README and the
NPS cache (`iowa-2026-12-31/nps-cache`) where present; no Overpass.

| Category | Score |
|---|---|
| Massing/roof | 4.0 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **3.40** |

Verdict: **HELD** (pass = mean >= 3.5, no category < 3, footprint fit
>= 3); status `held`, footprint_problem `too-small`, publishable:
false.

Half-hex turret with red-tile pediment tympanum, wrap porch/balcony/columns/steps, crown chimney with pots, buff brick and pyramidal tile hip all legible. Held on fit only: porch/turret/porte-cochere projections extend beyond main-block-only rectangle.
