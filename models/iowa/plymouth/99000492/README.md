---
nrhp_ref: '99000492'
name: Le Mars Central High School
state: iowa
county: Plymouth
city: Le Mars
address: 335 1st Ave. SW
gers_id: bc72c277-4191-4e47-a0f0-e41f81c8edeb
status: held
held_reason: "1905/1924/1952 masses fill merged outline, dark brick + pale glass-block grid + regular classroom bays legible; east pediment/Palladian entrance/quoins present but small at complex scale, 1952 volume identity unverified, flat roofs vs documented slate/tile. Mean below pass."
footprint_problem: too-big
lon: -96.16831229
lat: 42.78876428
eave_height_m: 11.2
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000492.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000492.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000492
quality:
  verdict: HELD
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.0, materials_color: 3.5, footprint_fit: 3.0}
  footprint_problem: too-big
  held_reason: "1905/1924/1952 masses fill merged outline, dark brick + pale glass-block grid + regular classroom bays legible; east pediment/Palladian entrance/quoins present but small at complex scale, 1952 volume identity unverified, flat roofs vs documented slate/tile. Mean below pass."
  review_status: "independent re-judge stage 5 (did not sculpt/fix), 2026-12-31; see Independent Re-Judge section"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -96.16831229
  lat: 42.78876428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000001400000037b9292fc30a58c06f1f03c3036545402f8e2507c70a58c02e5e87c503654540236d3e09c70a58c00eba298afc6445404c1762f5c70a58c0a379008bfc6445401777cdf5c70a58c0dfdfa0bdfa644540d5b551f8c70a58c01312c4d4f1644540953435bfd00a58c0254fa3daf16445405473b9c1d00a58c03621ad31e8644540a2276552c30a58c065a54929e86445400d688e51c30a58c0a0f94102eb644540e4e8e04fc30a58c0a35c1abff0644540252026e1c20a58c0a35c1abff064454090604fe0c20a58c0d08c8f60f4644540198c1189c20a58c0d08c8f60f464454085cc3a88c20a58c01d9430d3f6644540ba6ccf87c20a58c0b638190bf964454001bd70e7c20a58c0b638190bf9644540a29d2ee6c20a58c026cee561fc6445402b984231c30a58c026cee561fc64454037b9292fc30a58c06f1f03c303654540
  bbox: [-96.1689915, 42.788335, -96.1681232, 42.7891776]
publishable: false
---

# 99000492 - Le Mars Central High School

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

1905 Colonial Revival school (Atchison & Edbrooke) 126ft front x 77ft deep facing east, two stories + basement standing 6ft8 above grade, very dark reddish-black Des Moines vitrified brick, white Bedford stone basement/trim, slate/tile roof, central portion projects 6ft; 1924 addition runs south then west, open-E, similar look, auditorium/gymnasium west; 1952 non-contributing Industrial addition 82x60ft glass block. Photos: east front pedimented centre, quoins, arched entrance with Palladian fan, regular tall classroom windows, basement windows, chimney; south 1924 wing long regular bays, parapet.

## Match decision / footprintProblem

Top candidate bc72c277 (score 39.2, dist 0.8m, 3626m2, 70.9x93.2m) covers 1905 + 1924 + non-contributing 1952 complex: footprintProblem too-big; all masses modelled at footprint extent with 1905 east block distinguished, 1952 not separately legible.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced above.
2. Openings/features: regular doors/windows/arches at nomination/photo counts.
3. Materials/refinement: foundation/bands/cornice/trim, palette below. Candidate was stage 3, judged HELD (see JUDGE.md).
5. Fix round per JUDGE.md (HELD 2.90, footprint too-big): projecting centre raised with true east pediment (gable triangle + tympanum inset + half-round window, replacing pale pyramid), arched Palladian entrance moved onto east front with double door, steps and pilasters, alternating Bedford-stone quoins on projection and 1905 corners, dark glazing vs white stone trim throughout, SE mass differentiated as pale glass-block grid (treated as 1952 volume - identity to verify at re-judge), floating courtyard band removed (bands per actual mass), chimney enlarged. Candidate = stage 5, HELD pending re-judge; judge scores above are stage-3, unchanged.

## Palette / heights

Wall [0.34, 0.2, 0.17, 1], roof [0.28, 0.27, 0.27, 1], accent [0.18, 0.22, 0.28, 1], texture brick.
Eave 11.2 m, total 13.4 m (nomination dimensions where given, else photo proportion / Overture height).

## Gaps

- 1952 glass-block section not separately identified in footprint; interior E-courtyard regularised; window counts regularised per classroom rhythm in photos.
- Independent re-judge of stage 5 owed; regression/detail pass to be done by judge against nomination/photos.

## Independent Re-Judge — stage 5

Independent judge (did not sculpt/fix), 2026-12-31. Verified `candidate.gltf`
is byte-identical to `rounds/stage-5.gltf`; `render.png` is newer than
stage 5 (not stale), with opposite-view renders checked where the documented
front faces away. Scored against nomination evidence in this README and the
NPS cache (`iowa-2026-12-31/nps-cache`) where present; no Overpass.

| Category | Score |
|---|---|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.0 |
| Materials/color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.30** |

Verdict: **HELD** (pass = mean >= 3.5, no category < 3, footprint fit
>= 3); status `held`, footprint_problem `too-big`, publishable:
false.

1905/1924/1952 masses fill merged outline, dark brick + pale glass-block grid + regular classroom bays legible; east pediment/Palladian entrance/quoins present but small at complex scale, 1952 volume identity unverified, flat roofs vs documented slate/tile. Mean below pass.
