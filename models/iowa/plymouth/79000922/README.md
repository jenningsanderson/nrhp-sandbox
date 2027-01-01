---
nrhp_ref: '79000922'
name: Le Mars Public Library
state: iowa
county: Plymouth
city: Le Mars
address: 200 Central
gers_id: cb3f4a5c-49d6-4c21-9f41-d57d423c404a
status: held
held_reason: "Pedimented pavilion, round arch, Ionic columns and steps verified in opposite view; paired tall windows, granite basement, pink/buff brick legible. Held on fit: 7.6m strip footprint, depth compressed vs documented 42x52ft, match unverified - coordinator re-match still owed."
footprint_problem: too-small
lon: -96.16576242
lat: 42.79006200
eave_height_m: 7.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000922.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000922.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000922
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.0}
  footprint_problem: too-small
  held_reason: "Pedimented pavilion, round arch, Ionic columns and steps verified in opposite view; paired tall windows, granite basement, pink/buff brick legible. Held on fit: 7.6m strip footprint, depth compressed vs documented 42x52ft, match unverified - coordinator re-match still owed."
  review_status: "independent re-judge stage 5 (did not sculpt/fix), 2026-12-31; see Independent Re-Judge section"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -96.16576242
  lat: 42.79006200
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000b0b8ee9c9c0a58c0e814e467236545401be20e8a9c0a58c08000080e1e654540221b48179b0a58c00ebbef181e654540ec91bc299b0a58c077cfcb7223654540b0b8ee9c9c0a58c0e814e46723654540
  bbox: [-96.1658089, 42.7899797, -96.165716, 42.7901443]
publishable: false
---

# 79000922 - Le Mars Public Library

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

1903 Carnegie library, Renaissance Revival, 42x52ft, pink/buff brick on high rock-faced granite basement, basically rectangular with recessed side centres (dumbbell), tall paired main-floor windows under continuous granite lintels in panels between engaged corner piers, very low hip roof, full entablature with denticular cornice, five-bay front, protruding centre entrance pavilion with triangular pediment (A.C. tympanum), entrance recessed in round keystone arch of granite voussoirs on Ionic marble columns in antis. Photo confirms arched portico, paired windows, basement windows.

## Match decision / footprintProblem

Index candidate cb3f4a5c (score 33.7, dist 6.3m, 131m2) is only a 7.6x18.2m strip, far narrower than documented 42x52ft (12.8x15.8m): footprintProblem too-small, assumptive match unverified; five-bay front modelled on long west side, depth compressed to footprint. Coordinator should re-match (northern candidates 687f8a64/1aad0906 are closer in size).

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced above.
2. Openings/features: regular doors/windows/arches at nomination/photo counts.
3. Materials/refinement: foundation/bands/cornice/trim, palette below. Candidate was stage 3, judged HELD (see JUDGE.md).
5. Fix round per JUDGE.md (HELD 2.90, footprint too-small): pavilion projected to u=-5.7 with true triangular pediment (west gable triangle + tympanum inset, replacing pyramid token), arch enlarged to 3.5m with keystone, Ionic columns r=0.33 with capitals/bases, paired tall windows, recessed side centres (dumbbell), hip lowered to 8.35m. Too-small strip footprint documented; re-match to northern candidates remains coordinator's, GERS unchanged here. Candidate = stage 5, HELD pending re-judge; judge scores above are stage-3, unchanged.

## Palette / heights

Wall [0.72, 0.55, 0.42, 1], roof [0.3, 0.3, 0.32, 1], accent [0.2, 0.26, 0.32, 1], texture brick.
Eave 7.4 m, total 9.4 m (nomination dimensions where given, else photo proportion / Overture height).

## Gaps

- Depth compressed by too-small footprint; dumbbell side recesses token; A.C. lettering not modelled.
- Independent re-judge of stage 5 owed; regression/detail pass to be done by judge against nomination/photos.

## Independent Re-Judge — stage 5

Independent judge (did not sculpt/fix), 2026-12-31. Verified `candidate.gltf`
is byte-identical to `rounds/stage-5.gltf`; `render.png` is newer than
stage 5 (not stale), with opposite-view renders checked where the documented
front faces away. Scored against nomination evidence in this README and the
NPS cache (`iowa-2026-12-31/nps-cache`) where present; no Overpass.

| Category | Score |
|---|---|
| Massing/roof | 3.0 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.5 |
| Footprint fit | 2.0 |
| **Mean** | **3.10** |

Verdict: **HELD** (pass = mean >= 3.5, no category < 3, footprint fit
>= 3); status `held`, footprint_problem `too-small`, publishable:
false.

Pedimented pavilion, round arch, Ionic columns and steps verified in opposite view; paired tall windows, granite basement, pink/buff brick legible. Held on fit: 7.6m strip footprint, depth compressed vs documented 42x52ft, match unverified - coordinator re-match still owed.
