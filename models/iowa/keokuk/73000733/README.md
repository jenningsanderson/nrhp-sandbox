---
nrhp_ref: '73000733'
name: Masonic Opera House
state: iowa
county: Keokuk
city: What Cheer
address: 201 Barnes St.
gers_id: 8c8d152b-cad8-4783-8d0e-20849cedad99
status: finished
footprint_problem: none
held_reason: null
lon: -92.35491350
lat: 41.40142500
eave_height_m: 12.2
total_height_m: 14.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000733.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000733.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000733
quality:
  verdict: PASS
  score: 3.50
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: null
  review_status: "independent re-judge (did not sculpt/fix), post-finalize candidate, 2027-01-01"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.35491350
  lat: 41.40142500
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000008600e0d8b31657c0e77118cc5fb344408600e0d8b31657c0145ad6fd63b34440d0b359f5b91657c0145ad6fd63b34440d0b359f5b91657c0e77118cc5fb344408600e0d8b31657c0e77118cc5fb34440
  bbox:
  - -92.3551025390625
  - 41.40135955810547
  - -92.3547134399414
  - 41.4014892578125
publishable: true
---

# 73000733 - Masonic Opera House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (same-agent review
fix round). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with the nomination photos. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **HELD** pending independent judge (same-agent second pass mean
3.50, not an independent verdict). Nomination Text+Photos PDFs
digitized, read/viewed (cache-first in iowa nps-cache, paced sequential
fetch 2026-12-31, no 429); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1893-94 opera house, appearance of three-story building 50x100 ft (15.2x30.5 m), middle story balcony level, top floor originally Masonic Temple with emblems in small decorative pediment at top, brick with Romanesque round-head windows and corbels at cornice, horizontal rock-faced stone bands dividing story heights, four front doors reconstructed, formed sheet-metal pediment/cornice. Photo: entrance (east) front with large central round arch over doors, paired rectangular windows lower, five round-arch top windows, north side round-arch upper + rectangular lower, stone bands, corbelled cornice.

## Match decision / footprintProblem

Footprint 31.1x14.1 m E-W rectangle vs nomination 30.5x15.2 m, point-in-footprint; front east to Barnes St per photo caption. footprintProblem: none. Anchor = footprint ring vertex-mean
(-92.35491350, 41.40142500), unverified; placement never
uses the NRHP locator point. Coordinator to update index status/anchor/
footprintProblem from this README (index not touched here).

## Stages

1. Massing: footprint-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination bay counts, regular strip-built sash (no bowtie/X).
3. Materials/refinement: bands, coursing/clapboard lines, brackets, sign/date/emblem ticks, foundation.
5. Fix round after same-agent second-pass review vs photos: Sign panel over great arch + central emblem light.

## Palette / heights

Wall [0.62, 0.36, 0.28, 1], roof [0.34, 0.32, 0.3, 1], accent [0.26, 0.34, 0.4, 1], texture
brick. Eave 12.2 m, total 14.3 m (nomination
dimensions where given, else photo proportion).

## Gaps

- Largest discrepancy (same-agent): Pediment/emblem simplified; interior balcony/temple not modelled.
- Interior, unseen elevations (labelled undocumented where photos do not
  cover them), and fine ornament are simplified; no photo textures.
- Independent judge not yet run: status remains **HELD**, scores above are
  same-agent and must not be read as independent.

## Same-agent second pass (2026-12-31, sculptor - NOT independent)

Scores: massing/roof 3.5, openings/bays 3.5, features
3.5, materials/color 3.5, footprint fit 3.5; mean
3.50. Verdict **HELD** pending independent judge.
footprint_problem: none. Largest discrepancy: Pediment/emblem simplified; interior balcony/temple not modelled. Stage-5 fix:
Sign panel over great arch + central emblem light. Regression/detail check: regular windows/bay rhythm retained, no
bowtie/X openings, silhouette details checked against nomination text +
NPS photos. Full text in `JUDGE.md`. Candidate sha256 at README write:
`8cf482d627ba762e6e5a90a0f1099bba1285e85954f8c0c310ba2e04619ff290`.

## Independent Re-Judge — stage 5

Independent judge (did not sculpt/fix these), 2026-12-31, Iowa W3-16 +
keokuk pair. Candidate verification: candidate.gltf != rounds/stage-5.gltf: candidate == rounds/stage-6.gltf (md5 19498c3c; stage-5 md5 b82d1a75) - judged the actual candidate (stage 6); render.png labelled stage-6 and post-dates candidate, fresh render checked. Evidence: README evidence
summary spot-checked against NPS nomination text/photos in cache
`iowa-2026-12-31/nps-cache` (cache-first, no fetch, never Overpass);
fresh render compared with nomination photos. Pass = mean >= 3.5, no
category < 3, footprint fit >= 3.

- massing/roof: 3.5
- openings/bays: 3.5
- features: 3.0
- materials/color: 3.5
- footprint fit: 3.5
- mean: 3.40
- verdict: HELD
- footprint_problem: none

Largest discrepancy: East great arch is a solid blue infill vs the glazed broad arch over four doors in the NPS east/north photo; sheet-metal pediment is a white slab on the roof edge without Masonic emblems; sign panel reads as white triangle beside the arch. Five top round-arch windows now present.

Regression/detail pass: Stone story bands, corbelled cornice, side round-arch upper/rectangular lower rhythm retained; regular openings.

Fix next round: address largest discrepancy above (footprint
rematch/re-anchor is coordinator's where flagged), then independent
re-judge; ship everything with quality noted, iterate up to 10 rounds
while improving.

## Independent Re-Judge — post-finalize candidate

Independent judge (did not sculpt/fix this building), 2027-01-01. Wave-3
finalize found sculpt.py edited after the last judged stage; this re-judge
scores the current candidate only. Candidate verification: candidate.gltf
md5 480ed2dcab78a4cb2839b1071704482f (rounds/stage-7.gltf) — identical to the last saved rounds stage. render.png was stale (2027-01-01 03:13 UTC, before sculpt.py 03:15 UTC); rendered fresh in-dir from candidate.gltf with pipeline/render_gltf_png.py and viewed.
Evidence: NPS nomination text+photos cache-first in iowa-2026-12-31/nps-cache (73000733-text.pdf/-photos.pdf, no fetch); Section 7 spot-checked (50x100 ft, brick, round-head windows, corbels, rock-faced stone bands, pediment emblems) and photo p.1 viewed. README/sculpt.py read. Pass = mean >= 3.5, no
category < 3, footprint fit >= 3.

- massing/roof: 3.5
- openings/bays: 3.5
- features: 3.5
- materials/color: 3.5
- footprint fit: 3.5
- mean: 3.50
- verdict: PASS
- footprint_problem: none

Largest discrepancy: Pediment still reads as a small pale slab/gable on the roof edge and its Masonic emblem discs are barely legible vs the prominent sheet-metal pediment with emblems in the NPS photo; great-arch glazing is solid blue without the photo's divided lights over the four doors.

Regression/detail pass: Stage-7 vs judged stage 6: great arch now glazed (arched glass strips) over four white doors, sign-panel white triangle gone, five top round-arch windows plus blind brick arches retained, stone story bands/corbels and side round-arch-upper/rectangular-lower rhythm regular, no bowtie/X openings. No complexity added without evidence.

Fix next round: Optional polish only: enlarge/raise pediment toward photo proportion and make emblems legible; add divided-light mullions to great-arch glazing. Ship everything with quality noted; iterate up
to 10 rounds while improving.
