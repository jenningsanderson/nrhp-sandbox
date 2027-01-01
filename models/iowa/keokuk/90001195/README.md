---
nrhp_ref: '90001195'
name: Hayesville Independent School
state: iowa
county: Keokuk
city: Hayesville
address: 231 Washington St.
gers_id: 811556cb-0598-4b5e-b3f1-4629e1a6656f
status: held
held_reason: "independent re-judge stage-5 mean 2.90 below pass bar/gate; DEMOLISHED 2010, delisted 2014: identity/footprint gate overrides reconstruction quality, matched footprint is not the school, leaveOffMap must stay. As historic form, flanking doo"
footprint_problem: demolished
lon: -92.24988000
lat: 41.26425950
eave_height_m: 7.4
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001195.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001195.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001195
quality:
  verdict: HELD
  mean: 2.90
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 4.0, footprint_fit: 1.0}
  footprint_fit: 1.0
  footprint_problem: demolished
  held_reason: "independent re-judge stage-5 mean 2.90 below pass bar/gate; DEMOLISHED 2010, delisted 2014: identity/footprint gate overrides reconstruction quality, matched footprint is not the school, leaveOffMap must stay. As historic form, flanking doo"
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31; see Re-Judge section below"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.24988000
  lat: 41.26425950
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
publishable: false
leaveOffMap: "demolished 2010, delisted 2014 - historic reconstruction only, do not present as extant"
---

# 90001195 - Hayesville Independent School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean standalone final script). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix, = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
photos. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **HELD** independent re-judge stage-5 complete, HELD (see Re-Judge) (render: SW (west front + south)). NPS Text+Photos cache-first in iowa nps-cache (paced sequential
fetch 2026-12-31, no 429); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1897 two-storey rectangular wood-frame school, white painted clapboards, locally quarried stone foundation, medium-pitch hipped asphalt roof, Greek Revival overtones: shouldered architrave trim, cornerboards, plain frieze under roofline, pediment capping projecting bay/bell tower. Photos in Text PDF (Photos PDF not digitized): projecting front bay with pediment and open belfry with pyramidal cap, doors flanking bay, tall narrow sash (side 5 lower / 4 upper, rear 3 per floor), chimney. NPS file: demolished 2010, removed from Register 2014-10-15.

## Match decision / footprintProblem

Building demolished 2010 and delisted 2014; matched footprint 8.5x22.2 m is not the school (replacement/other building on/near site). Historic form modelled at photo proportions centred on anchor as a held reconstruction. footprintProblem: demolished. Anchor = footprint ring vertex-mean
(-92.24988000, 41.26425950), unverified; placement never uses the
NRHP locator point. Coordinator to update index status/anchor/
footprintProblem from this README (index not touched here).

## Stages

1. Massing: footprint/nomination-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination bay counts, regular strip-built sash (no bowtie/X).
3. Materials/refinement: bands, foundation, brackets/dentils, sign/plaque/emblem ticks.

## Palette / heights

Wall [0.9, 0.88, 0.82, 1], roof [0.3, 0.29, 0.28, 1], accent [0.24, 0.3, 0.36, 1], texture
clapboard. Eave 7.4 m, total 12.6 m.

## Stage 5 fix (per JUDGE.md, re-judged below)

DEMOLISHED 2010, delisted 2014 - labelled historic reconstruction only, leaveOffMap set in sculpt extras and below; must not be presented as extant and matched footprint is not the school. Stage-5 only makes the historic front legible for verification: flanking doors enlarged (1.25 m) with pediment slabs and steps, belfry posts thickened. Re-rendered from SW front viewpoint to verify flanking doors/pediment bay. Coordinator: set leaveOffMap in index.

## Gaps

- DEMOLISHED 2010 - model is historic reconstruction, must not be presented as extant; front orientation unverified (front placed west); exact plan dimensions not in nomination text read, proportions from photos.
- Interior, unseen elevations (labelled undocumented where photos do not
  cover them), and fine ornament are simplified; no photo textures.
- Stage-5 independently re-judged below: status **HELD**, scores in front matter are the re-judge scores.

## Re-Judge (independent, stage-5, 2026-12-31)

Independent re-judge (did not sculpt); render.png (stage-5) viewed against
nomination evidence in this README/JUDGE.md. Pass = mean >= 3.5, no category
< 3, footprint fit >= 3; identity gates hold. No sculpt/index/JUDGE edits.

| Category | Score |
|---|---|
| Massing/roof | 3.5 |
| Openings/bays | 3.0 |
| Features | 3.0 |
| Materials/color | 4.0 |
| Footprint fit | 1.0 |
| **Mean** | **2.90** |

Verdict: **HELD** (publishable: false, footprint_problem: demolished).

Largest discrepancy: DEMOLISHED 2010, delisted 2014: identity/footprint gate overrides reconstruction quality, matched footprint is not the school, leaveOffMap must stay. As historic form, flanking doors now legible but belfry/pediment bay is small/hidden under pyramidal cap, chimney reads skeletal white, and side sash count in render (4 lower) does not match evidence (5 lower/4 upper).

Next fix: Coordinator set leaveOffMap in index, present only as labelled historic reconstruction; if retained, correct side bay count and enlarge belfry/pediment legibility.

Regression/detail: openings regular, no irregular overlap; belfry/chimney silhouette present but weak; demolished gate is decisive.
