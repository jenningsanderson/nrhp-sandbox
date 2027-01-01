---
nrhp_ref: '96000697'
name: Hughes, David and M. Maria, House
state: iowa
county: Iowa
city: Williamsburg
address: 101 W. Penn St.
gers_id: 6e8b4d1f-e597-4880-b6c3-d2d628067d59
status: held
held_reason: "independent judge mean 3.10 below pass bar / footprint fit 3.0; largest: porch roofs still heavy/steep segmented slabs vs low pedimented portico+wraparound porch in photo"
lon: -92.00779872
lat: 41.65946644
eave_height_m: 7.4
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000697.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000697.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000697
quality:
  verdict: HELD
  score: 3.10
  mean: 3.10
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.5, materials_color: 3.0, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: none
  held_reason: "independent judge mean 3.10 below pass bar / footprint fit 3.0; largest: porch roofs still heavy/steep segmented slabs vs low pedimented portico+wraparound porch in photo"
  review_status: independent
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.00779872
  lat: 41.65946644
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000b000000fa9b5088800057c0881634886ad44440b8d73851810057c0881634886ad44440477b174a810057c08a28dce165d44440e9a9c42b7f0057c013ded4f665d4444042ad0e257f0057c05f13888d68d444403602f1ba7e0057c0894a7e1f69d4444018a42ab77e0057c05303722e6ad44440895c70067f0057c0cf66d5e76ad44440128596757f0057c01184752d6bd444405f926f5b800057c0708cae1c6bd44440fa9b5088800057c0881634886ad44440
  bbox:
  - -92.00789642333984
  - 41.659358978271484
  - -92.00772094726562
  - 41.65952682495117
publishable: false
---

# 96000697 - Hughes, David and M. Maria, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (same-agent review
fix round). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with the nomination photos. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **HELD** pending independent judge (same-agent second pass mean
3.10, not an independent verdict). Nomination Text+Photos PDFs
digitized, read/viewed (cache-first in iowa nps-cache, paced sequential
fetch 2026-12-31, no 429); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1901 free-classic Queen Anne, 2.5 story balloon frame, wraparound porch, hipped roof with front dormer and cross gables, metal-roofed tower with finial (wooden tower railing removed), limestone foundation, patterned masonry chimney, different siding each story (wide/narrow boards 1st, narrow 2nd, fishscale shingles attic), one-story open porch classic columns/turned spindles/dentils/pedimented portico with raised carvings, ornate brackets/modillion cornice 2nd-3rd, 8-ft oak double front doors, east entries, west portico entry, south 2nd-story balcony, 1/1 windows in 3-4 window bays, bay windows several rooms, Tudor casements attic/west. Photos: front portico+tower+cross gable, wraparound porch corner under tower, front elevation in snow.

## Match decision / footprintProblem

Footprint complex polygon 15.7x17.9 m incl. porch/tower bulges, area 197.3 m2; house+porch+tower modelled inside it, modern garage west not modelled. footprintProblem: none. Anchor = footprint ring vertex-mean
(-92.00779872, 41.65946644), unverified; placement never
uses the NRHP locator point. Coordinator to update index status/anchor/
footprintProblem from this README (index not touched here).

## Stages

1. Massing: footprint-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination bay counts, regular strip-built sash (no bowtie/X).
3. Materials/refinement: bands, coursing/clapboard lines, brackets, sign/date/emblem ticks, foundation.
5. Fix round after same-agent second-pass review vs photos: Porch roofs flattened, south balcony added, fishscale attic band.

## Palette / heights

Wall [0.88, 0.84, 0.74, 1], roof [0.3, 0.29, 0.28, 1], accent [0.3, 0.38, 0.42, 1], texture
clapboard. Eave 7.4 m, total 12.6 m (nomination
dimensions where given, else photo proportion).

## Gaps

- Largest discrepancy (same-agent): Porch roofs too steep/heavy; tower/porch junction and siding variety simplified.
- Interior, unseen elevations (labelled undocumented where photos do not
  cover them), and fine ornament are simplified; no photo textures.
- Independent judge not yet run: status remains **HELD**, scores above are
  same-agent and must not be read as independent.

## Same-agent second pass (2026-12-31, sculptor - NOT independent)

Scores: massing/roof 3.0, openings/bays 3.0, features
3.5, materials/color 3.0, footprint fit 3.0; mean
3.10. Verdict **HELD** pending independent judge.
footprint_problem: none. Largest discrepancy: Porch roofs too steep/heavy; tower/porch junction and siding variety simplified. Stage-5 fix:
Porch roofs flattened, south balcony added, fishscale attic band. Regression/detail check: regular windows/bay rhythm retained, no
bowtie/X openings, silhouette details checked against nomination text +
NPS photos. Full text in `JUDGE.md`. Candidate sha256 at README write:
`9ca22e7e2b59f4e38697795a6b781a1a744e0dc930b16177039f5e6c146d59e8`.
