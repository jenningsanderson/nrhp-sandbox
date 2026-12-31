---
nrhp_ref: '80004585'
name: St. Sergius Chapel
state: alaska
county: Bethel
city: Chuathbaluk
address: In Chuathbaluk
gers_id: cd22b7d4-053a-49a6-92b3-1d089c4a621b
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: wrong-shape'
lon: -159.24408885833333
lat: 61.57161601666667
eave_height_m: 3.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004585.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004585.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004585
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: wrong-shape
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: wrong-shape'
  sculptor_agent: e83475c1-e1cb-4f30-9afa-8b0a029b5d33
  judge_agent: 658966cf-3f6d-4f9a-84c5-029fad2bea6b
  fix_agent: null
  rejudge_agent: 42a3c9ce-71ab-4445-961a-a0634d1c1443
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -159.24408885833333
  lat: 61.57161601666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000d13b1570cfe763c0ba0155922bc94e409f61c504d0e763c066cfaff72cc94e40a1e2ee62d0e763c0909614692cc94e402a3cc32fd0e763c0ae539bee2bc94e402a6ad553d0e763c0e4ae14b82bc94e40d4015a04d0e763c0550ed2f82ac94e40846d1f4dd0e763c02c05ee8a2ac94e4096ad9a8ccfe763c0d3abb7bc28c94e40197849f7cee763c0fe5eaf5527c94e400502f802cee763c0cda6c8c628c94e40557c8d6ecee763c0df2527c929c94e405490fa46cfe763c0c06268d02bc94e40d13b1570cfe763c0ba0155922bc94e40
  bbox:
  - -159.24420166015625
  - 61.57150650024414
  - -159.243896484375
  - 61.571685791015625
publishable: false
---

# 80004585 - St. Sergius Chapel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "centrally balanced design, with the three major elements measuring in length, from west to east, 12'3", 26'9", and 14'6"... in width, 12'5", 23'11", and 15'1""
- "The roof of the central chamber is a low-angle hip, with the entire hip covered by an octagonal cylinder upon which rests an onion-shaped dome... roofs of the east and west chambers are medium gabled, and from the mid-point of the ridge line of each springs a lesser model of this same cross-surmounted figure"
- "main entrance is at the west wall of the vestibule, through a pair of double-leaf vertically-paneled doors, with an open-sided porch"
- "outer walls... covered by shingles, the roof surfaces by galvanized metal"
- Photo p.1: dark shingle walls, white trim/skirt, raised on pilings, porch left, large central onion dome, smaller west dome.

## Match decision

Explicit reassignment: candidate `cd22b7d4` named 'St. Sergius Orthodox Chapel' 86.3 m from NRHP point (score 19.8, name-sim 0.79) accepted over nearer unnamed sheds; NRHP point treated as coarse. Outline stepped/loose 19.2x7.9 m vs nomination 16.3 m tri-part: footprintProblem wrong-shape (provisional). Model to nomination dims.

## Stages

1. Massing: tri-part vestibule/nave/altar raised on pilings, porch with posts/deck/gable, three onion domes with crosses.
2. Openings/features: nave/altar/vestibule windows, double-leaf entry, south door, porch rails/steps.
3. Materials/refinement: white skirt bands, pilings.
5. Judge fix (stage 5): low central hip (ridge 4.65 m), true onion profile (octagonal drum + bulbous belly + neck tip + cross) centre and smaller east/west, medium end gables, dark shingle walls with white skirt/trim, paired vertical sashes N/S, bell opening + bell in vestibule west gable, total height cut 9.6 to 7.8 m. Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping and tan-wall rendering in centroid-sorted viewers.

## Palette / heights

Dark brown shingle walls, galvanized light roofs, white trim/skirt. Nave eave 3.8 m, high cross 9.6 m (photo proportion).

## Gaps

- Footprint wrong-shape/too large vs 94 m2 tri-part plan remains; model to nomination dims inside it. Onion profile is stepped-cylinder approximation.

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): HELD, mean 2.40. Stage-5 fix above addresses its largest discrepancy/fix instructions. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/2.0), footprintProblem `wrong-shape`.
