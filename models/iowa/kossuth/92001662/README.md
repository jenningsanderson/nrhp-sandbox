---
nrhp_ref: '92001662'
name: Lu Verne City Jail
state: iowa
county: Kossuth
city: Lu Verne
address: 307 Third St.
gers_id: 021d8222-d719-432f-8288-b5d83fdd6448
overture_version: 1
status: finished
held_reason: null
lon: -94.0836907
lat: 42.91094797
eave_height_m: 2.3
total_height_m: 3.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001662.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001662.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001662
sculpt: sculpt.py
anchor:
  lon: -94.0836907
  lat: 42.91094797
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000d1274dde5b8557c0105432a59a7445409b87b8de5b8557c03b072a3e997445408a952c825a8557c03b072a3e99744540c035c1815a8557c07b945ba49a744540d1274dde5b8557c0105432a59a744540
  bbox: [-94.0837323, 42.9109266, -94.0836491, 42.9109694]
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  mean: 3.60
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_problem: too-big
  held_reason: null
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001662 - Lu Verne City Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself
(final clean script = stage 5). Rounds `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement),
`stage-5.gltf` (= candidate, judge-fix round; no stage 4, judge gate). `render.png` via `pipeline/render_gltf_png.py`,
compared with nomination photos. No generic generator, no photo textures.
Status: **held** (independent judge 2026-12-31, mean 3.40, HELD; see JUDGE.md). Index/county README are the coordinator's;
not touched here. Nomination PDFs cache-first from NPS npgallery
(sequential, no 429); Section 7 read, photos viewed as noted.

## Evidence
Section 7 + Photos PDF: 1912 calaboose, molded cement block rusticated-stone pattern, concrete footing, asphalt gable roof, faces north; double board doors east end north facade, single west door, 4-light casements N+S with horizontal bars, no ornament; CITY JAIL 1912 sign post in Photo 1. Mapillary not needed.

## Footprint / match
none - named Overture match Lu Verne City Jail; footprint 6.8x4.7 m vs nomination 20x14 ft (6.1x4.3 m), slight ML oversize noted.

## Stages
1 block+gable; 2 double doors, barred casements, west door, sign; 3 block course lines, footing, eave trim.

## Gaps
Heights photo-estimated; hose cart in photo not modelled.

## Judge
Independent judge (did not sculpt) 2026-12-31: mean 3.40 (massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint 3.5), verdict HELD, status held. footprint_problem checked: CHECKED minor: named Overture match 021d8222-d719-432f-8288-b5d83fdd6448 'Lu Verne City Jail'; footprint 6.8x4.7 m vs nomination 20x14 ft (6.1x4.3 m), slight ML oversize noted. No identity conflict. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Eave lowered 2.7 m -> 2.3 m toward the nomination's 7 ft wall height (ridge
3.25 m); doors/windows/bars/course lines rescaled so doors sit nearly to the
eave as photographed. CITY JAIL sign shrunk (0.94 m board, top 1.9 m) and
moved tight to the north front. Eave trim now on the north/south eaves only
(no detached board on the gable ends); footing lightened/on-plan. Saved
`rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains
**held** pending independent re-judge; quality scores unchanged.
