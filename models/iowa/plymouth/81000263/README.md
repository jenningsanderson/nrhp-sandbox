---
nrhp_ref: '81000263'
name: Plymouth County Courthouse
state: iowa
county: Plymouth
city: Le Mars
address: E. 3rd Ave.
gers_id: 2e6f5f4d-d2ec-4399-a8e4-6c2ce940b88d
status: finished
held_reason: null
footprint_problem: none
lon: -96.16151400
lat: 42.78993442
eave_height_m: 11.6
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000263.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000263.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000263
quality:
  verdict: PASS
  mean: 3.60
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_problem: none
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -96.16151400
  lat: 42.78993442
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000d000000bb0b9414580a58c08e78b29b19654540a3c9c518580a58c0664d2cf01565454075c7629b540a58c096d1c8e7156545408d093197540a58c05ef415a41965454005888219530a58c05ef415a4196545401dca5015530a58c0371ac05b2065454022533e04550a58c0371ac05b2065454022533e04550a58c054ff209221654540eba9d557570a58c0247b849a21654540eba9d557570a58c09622f94a20654540a96c5853590a58c0679e5c5320654540912a8a57590a58c08e78b29b19654540bb0b9414580a58c08e78b29b19654540
  bbox: [-96.161703, 42.789731, -96.161321, 42.790088]
publishable: true
---

# 81000263 - Plymouth County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script, FOOTPRINTS with gersId/version/outline,
anchor = footprint ring vertex-mean). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here (only this building directory).
Status: **held pending independent judge** — no judge scores yet, none fabricated.
Nomination Text+Photos PDFs digitized, read/viewed (NPS pdfhost, paced fetch,
cache in iowa-2026-12-31/nps-cache); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1901-02, Emil Miller builder, Portage-entry red sandstone facing entire building, giant pedimented tetrastyle Ionic portico principal feature, clock tower/cupola removed 1932 (not modelled), aluminum sash. Photo: raised basement + two floors, four giant columns, pediment, oculi between columns, paired windows in wings, wide entrance stair, heavy cornice/parapet.

## Match decision / footprintProblem

Top candidate 2e6f5f4d (score 34.7, dist 5.3m, 978m2, 31.3x39.5m, Overture height 10.48m) shape matches photo: main block, south-central portico projection, small north rear projection: footprintProblem none.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced above.
2. Openings/features: regular doors/windows/arches at nomination/photo counts.
3. Materials/refinement: foundation/bands/cornice/trim, palette below. Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.58, 0.34, 0.26, 1], roof [0.3, 0.28, 0.28, 1], accent [0.2, 0.24, 0.3, 1], texture ashlar.
Eave 11.6 m, total 15.0 m (nomination dimensions where given, else photo proportion / Overture height).

## Gaps

- Side/rear bay counts regularised from photo front; cupola absent per 1932 removal; stone carving token.
- Independent judge still owed; regression/detail pass to be done by judge against nomination/photos.
