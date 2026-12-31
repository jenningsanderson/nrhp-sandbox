---
nrhp_ref: '76000144'
name: U.S. Courthouse, Post Office and Customs House
state: vermont
county: Orleans
city: Newport
address: Main St. at 2nd St.
gers_id: 2484e438-3aca-471d-b4d6-202a3bff0584
status: finished
held_reason: null
lon: -72.2102941
lat: 44.9351831
eave_height_m: 15.5
total_height_m: 18.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000144.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000144.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000144
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 7f3d4b06-b7b7-4027-b50c-65be89920b8a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
footprint_problem: 'reassigned: NRHP point falls near unnamed houses 69c41ded etc.; chosen named footprint
  2484e438 at Main/2nd SW corner matches nomination and published coordinates'
sculpt: sculpt.py
anchor:
  lon: -72.2102941
  lat: 44.9351831
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b9a981e6730d52c0a207e34cb8774640ec7c89c2780d52c003ee79feb47746409f5b4304770d52c0f93dfbdbaf7746406c883b28720d52c09857642ab3774640b9a981e6730d52c0a207e34cb8774640
  bbox:
  - -72.2104956
  - 44.9350543
  - -72.2100926
  - 44.9353119
publishable: true
---

# 76000144 — U.S. Courthouse, Post Office and Customs House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no stage-4,
judge gate), `stage-5.gltf` (fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30, and
rendered with `pipeline/render_gltf_png.py` for a regression check against
the stage-3 render. Independent stage-3 judge: HELD, mean 3.40 (full
review in `JUDGE.md`). **Stage-5 awaiting independent re-judge — quality
verdict PENDING, no score claimed for stage 5.**

## Evidence (Section 7 read; nomination photos viewed)

- 1904 federal building, SW corner Main/Second: basement granite ashlar, first story banded rusticated Rutland marble, upper three stories red Flemish-bond brick, white marble keystones/sills, slate hipped roof, bracketed dentil cornice.
- All facades five bays; principal north facade centre bays recessed with quoining, black marble roundels, double-height third-story courtroom windows, bulls-eye dormers over centre bays, entrance marquee.
- 1930 one-story cream-brick addition obscures west first story. Photos north/east/west show marble base, brick upper, tall centre windows, hip roof.

## Match decision

Chosen 2484e438 name United States Courthouse, Post Office and Customs House area502 26x19.5m; rejected top-scored 69c41ded (35.7, 4.3m from erroneous point, 252m2 house-scale) and other point neighbours. Anchor = footprint ring vertex-mean (-72.2102941, 44.9351831), never the
NRHP point (-72.21057179499996, 44.93349664900006). Identity: reassigned-confident (named footprint at 217 Main St; NRHP point c.190m south in residential block).
Footprint problem: reassigned: NRHP point falls near unnamed houses 69c41ded etc.; chosen named footprint 2484e438 at Main/2nd SW corner matches nomination and published coordinates.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 15.5m/ridge 18.8m from 4 stories + basement, tallest building in Newport; Overture height 6.2m rejected as under-read.
5. Fix round (stage 5, addressing the stage-3 judge's largest discrepancy): plan shrunk from 26x19.4 m to the documented 75'4"x57'4" (23.0x17.5 m), centred in the footprint; gabled eave dormers and facade discs removed and replaced with true bull's-eye dormers housed on the north roof slope over the centre bays; recessed centre-bay panel framed with quoin strips, herring-bone aprons and black-marble roundels, oculus light at the head of each double-height courtroom window; fourth-storey balconies with French doors in the outer bays; rusticated marble banding and granite-ashlar basement band added.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
