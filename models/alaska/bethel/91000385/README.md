---
nrhp_ref: '91000385'
name: St. Nicholas Russian Orthodox Church
state: alaska
county: Bethel
city: Kwethluk
address: Lower Kuskokim R.
gers_id: b091dea0-b5d8-4cb9-b882-1e08913730fb
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -161.43811335
lat: 60.81090975
eave_height_m: 3.4
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000385.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000385.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000385
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 1.5
  footprint_fit: 1.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: e83475c1-e1cb-4f30-9afa-8b0a029b5d33
  judge_agent: 658966cf-3f6d-4f9a-84c5-029fad2bea6b
  fix_agent: null
  rejudge_agent: 42a3c9ce-71ab-4445-961a-a0634d1c1443
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -161.43811335
  lat: 60.81090975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000c00fa22062e64c0e42208a1cd674e40b566d075062e64c07aba04f1cb674e40bf9360bb052e64c04b7e1f69cb674e402d1098e2052e64c06fe4709cca674e4096c1621e032e64c0b726dd96c8674e404f159d76022e64c0f1321e00cc674e40f7729f1c052e64c0f6bb0befcd674e405ddceb49052e64c002b27c02cd674e400c00fa22062e64c0e42208a1cd674e40
  bbox:
  - -161.43829345703125
  - 60.8108024597168
  - -161.43777465820312
  - 60.810977935791016
publishable: false
---

# 91000385 - St. Nicholas Russian Orthodox Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "constructed of cedar, from its structural framework to the cedar shingles covering roof and walls... floor plan is rectangular, and resembles a ship... measures 51'8" x 10'6" [width as OCR'd; modelled wider per photo/vestibule]"
- "A vestibule, which rises into a handsome belltower with square base, is centered on the west facade. It is a square room measuring 12'7" on a side and has a low angle hip roof surmounted by the belltower"
- "Four wood-framed windows are located at equal intervals along the south and north walls"
- "Two cupolas supporting onion-shaped domes... Blown off by high winds circa 1983... cupola with crown-shaped dome... removed in 1984 or 1985"
- Photo p.1: shingled walls, square tower base with two stacked round sunburst lights west, double doors, long nave right, cupolas absent.

## Match decision

Explicit reassignment: candidate `b091dea0` named 'St. Nicholas Church' 125.8 m from NRHP point (score 17.0, name-sim 0.68) accepted over nearer unnamed building; outline complex 24.8x12.3 m / 272 m2 vs nomination c.19.6 m total length: footprintProblem too-big (provisional). Model to nomination dims.

## Stages

1. Massing: square vestibule + hip roof, square belltower base, long gabled nave.
2. Openings/features: four windows each side, double doors/steps, vestibule windows, round sunburst lights.
3. Materials/refinement: tower cap, log-sill bands, stovepipe.
5. Judge fix (stage 5): rebuilt to documented 51'8 total plan: narrow 10'6 ship-like nave behind wider 12'7 square vestibule/belltower base (proportions were inverted), four regular windows per side, stacked round sunburst lights west + one each tower side, double plank doors, thin flat tower cap (dome removed 1984-85), weathered cedar tones, invented black base bands removed. Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping and tan-wall rendering in centroid-sorted viewers.

## Palette / heights

Weathered cedar shingle walls, darker shingle roof. Eave 3.6 m, tower cap 6.85 m (photo proportion). Modelled in documented post-1985 state (cupolas/dome removed).

## Gaps

- Footprint too-big/complex (272 m2) remains; model to nomination dims centred in it. Removed cupolas/dome not modelled (documented present state).

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): HELD, mean 1.90. Stage-5 fix above addresses its largest discrepancy/fix instructions. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.9 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.0/1.5), footprintProblem `too-big`.
