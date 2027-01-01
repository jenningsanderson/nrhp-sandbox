---
nrhp_ref: '83000371'
name: St. Michael's Church, Cemetery, Rectory and Ancient Order of Hibernians Hall
state: iowa
county: Iowa
city: Parnell
address: E of Parnell on F 52
gers_id: d0cb82a6-6217-4165-8dce-7d194a67f038
status: held
held_reason: "independent judge mean 3.20 below pass bar / footprint fit 2.5; largest: footprint wider than nave and listing is church+rectory+AOH hall+cemetery complex, only church modelled"
lon: -91.91381427
lat: 41.59002143
eave_height_m: 7.0
total_height_m: 20.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000371.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000371.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000371
quality:
  verdict: HELD
  score: 3.20
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.0, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: one-of-several
  held_reason: "independent judge mean 3.20 below pass bar / footprint fit 2.5; largest: footprint wider than nave and listing is church+rectory+AOH hall+cemetery complex, only church modelled"
  review_status: independent
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -91.91381427
  lat: 41.59002143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000070000006d91b41b7dfa56c02516421889cb44400168942e7dfa56c03eeeb66686cb4440d8309e9c7cfa56c06e72535e86cb4440fcc165ba7cfa56c0170be82a82cb4440a454c2137afa56c09a5fcd0182cb444080acf1e379fa56c0ae6f16e588cb44406d91b41b7dfa56c02516421889cb4440
  bbox:
  - -91.91390228271484
  - 41.58990478515625
  - -91.91368865966797
  - 41.59012222290039
publishable: false
---

# 83000371 - St. Michael's Church, Cemetery, Rectory and Ancient Order of Hibernians Hall

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (same-agent review
fix round). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with the nomination photos. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **HELD** pending independent judge (same-agent second pass mean
3.20, not an independent verdict). Nomination Text+Photos PDFs
digitized, read/viewed (cache-first in iowa nps-cache, paced sequential
fetch 2026-12-31, no 429); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1867 church (complex with cemetery, 1885 rectory, 1899 A.O.H. Hall - matched church only modelled): imposing three-story bell tower at gable-end (south) entry, small buttresses flank round-arched door, tall round-arch windows length of structure, infilled gable-end windows, decorative brick bands at cornice, tower corbeling, stained glass, cross atop multi-sided tower roof, 13 ft rear (vestry) addition, 1920s stucco scored as brick over light brick, cornice returns removed. Photos: front south face, southeast corner, west side (5-6 tall side windows, cemetery).

## Match decision / footprintProblem

Footprint 16.7x23.9 m N-S polygon, area 341.7 m2: wider than church nave alone and listing is a complex (church+rectory+hall+cemetery); church only modelled inside footprint, rectory/hall flagged not modelled. footprintProblem: one-of-several. Anchor = footprint ring vertex-mean
(-91.91381427, 41.59002143), unverified; placement never
uses the NRHP locator point. Coordinator to update index status/anchor/
footprintProblem from this README (index not touched here).

## Stages

1. Massing: footprint-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination bay counts, regular strip-built sash (no bowtie/X).
3. Materials/refinement: bands, coursing/clapboard lines, brackets, sign/date/emblem ticks, foundation.
5. Fix round after same-agent second-pass review vs photos: Cornice band to trim, buttress caps, tower story band.

## Palette / heights

Wall [0.82, 0.74, 0.62, 1], roof [0.38, 0.36, 0.34, 1], accent [0.28, 0.36, 0.44, 1], texture
stucco. Eave 7.0 m, total 20.6 m (nomination
dimensions where given, else photo proportion).

## Gaps

- Largest discrepancy (same-agent): Footprint wider than nave / complex; rectory+hall not modelled; cornice band too blue.
- Interior, unseen elevations (labelled undocumented where photos do not
  cover them), and fine ornament are simplified; no photo textures.
- Independent judge not yet run: status remains **HELD**, scores above are
  same-agent and must not be read as independent.

## Same-agent second pass (2026-12-31, sculptor - NOT independent)

Scores: massing/roof 3.5, openings/bays 3.5, features
3.5, materials/color 3.0, footprint fit 2.5; mean
3.20. Verdict **HELD** pending independent judge.
footprint_problem: one-of-several. Largest discrepancy: Footprint wider than nave / complex; rectory+hall not modelled; cornice band too blue. Stage-5 fix:
Cornice band to trim, buttress caps, tower story band. Regression/detail check: regular windows/bay rhythm retained, no
bowtie/X openings, silhouette details checked against nomination text +
NPS photos. Full text in `JUDGE.md`. Candidate sha256 at README write:
`f586c096458b4116a7a56b41019033a6c698a2a09fdd4e77ca6ac3b8deed98a5`.
