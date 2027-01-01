---
nrhp_ref: '99000831'
name: Bedford Oil Company Station
state: iowa
county: Taylor
city: Bedford
address: 601 Madison
gers_id: fc51aa1b-0175-4b1a-b5f2-022b3b01557f
status: finished
held_reason: null
footprint_problem: none
lon: -94.72112168
lat: 40.66723816
eave_height_m: 4.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000831.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000831.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000831
quality:
  verdict: PASS
  score: 3.50
  mean: 3.50
  scores: {massing_roof: 3.0, openings_bays: 3.5, features: 3.0, materials_color: 4.0, footprint_fit: 4.0}
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31 stage-3; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.72112168
  lat: 40.66723816
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000b000000e6f16a6f26ae57c08f83b7ac67554440bcc8a94228ae57c0b3fd75b8675544402d25cb4928ae57c0a3844f2965554440c993a46b26ae57c0ea4aba1c6555444040f5b46826ae57c04390831266554440648918c025ae57c05bd2510e665544402ed27aae25ae57c02203d42f6c5544409851877027ae57c0467d923b6c55444069cdea7827ae57c01200773469554440fe33396b26ae57c06b03c12d69554440e6f16a6f26ae57c08f83b7ac67554440
  bbox: [-94.721209, 40.6671482, -94.7210499, 40.6673655]
publishable: true
---

# 99000831 - Bedford Oil Company Station

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **finished** (independent judge PASS mean 3.50; see JUDGE.md). Nomination Text+Photos PDFs digitized, in cache, read/viewed; Mapillary not needed.

## Evidence (nomination description read; photos viewed)

1928 single-storey Mission/Spanish Colonial Revival filling station (south) + 1929 service garage (north) + connecting building; stucco, low-slope roof, decorative curved parapet at filling station; west front two arched windows + three arched doorways, south two arched windows + smaller attic arched window in parapet; porte-cochere removed 1976 leaving slender steel columns on brick bases; originally white/red trim, at nomination medium gray with dark gray trim. Photo west facade: two garage doors north, arched filling-station front south, stepped Mission parapet.

## Match decision

Top candidate kept: NRHP point in footprint, L-shaped outline matches south filling station + north garage + connector in plan and west-front orientation. footprint_problem: none. Anchor unverified (vertex-mean).

## Stages

1. Massing on footprint outline (see sculpt.py `massing`).
2. Openings/features: regular rectangular/arch openings, doors, porch/portico per evidence.
3. Materials/refinement: bands/cornice/parapet/trim, palette below. Candidate = stage 3, held pending judge.

## Palette / heights

Wall [0.68, 0.68, 0.66, 1] (baseColorFactor set, texture stucco), roof [0.35, 0.33, 0.31, 1],
accent [0.2, 0.2, 0.22, 1]. Eave 4.6 m, total 5.6 m
(documented size / photo proportion).

## Gaps

- Secondary elevations regularised where nomination/photos are silent; no
  statue/spire/cupola added where none documented (silhouette checked).
- Independent judge 2026-12-31: PASS mean 3.50 (massing 3.0, openings 3.5, features 3.0, materials 4.0, footprint 4.0); footprint_problem: none. See JUDGE.md.

## Independent judge (2026-12-31, did not sculpt)

PASS mean 3.50; scores massing/openings/features/materials/footprint = 3.0/3.5/3.0/4.0/4.0; footprint_problem: none. L-plan (south filling station + north garage + connector), documented west-front arched windows/doorways, two garage doors, stepped Mission parapet boxes and porte-cochere columns on brick bases are present in the script; medium-gray stucco/dark trim matches nomination-era colors. Largest discrepancy: roofs render as pitched/hipped dark masses where photos show near-flat roofs behind parapets, and the curved Mission parapet is token stepped boxes; render viewpoint is from the rear/NE, hiding the west front that the nomination photo shows — re-render from the west for the package. Fix: Flatten roofs behind parapets, shape the curved parapet, re-render from west photo viewpoint. Passes exactly at the bar; any regression drops it to held. Full review in JUDGE.md.
