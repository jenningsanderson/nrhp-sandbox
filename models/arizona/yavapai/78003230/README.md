---
nrhp_ref: '78003230'
name: Gage/Murphy House
state: arizona
county: yavapai
city: Prescott
address: 105 S. Alarcon
gers_id: 566cc23a-e110-4abe-be87-dc5cc22b69fc
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.46560155
lat: 34.54148015
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003230.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003230.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003230
sculpt: sculpt.py
anchor:
  lon: -112.46560155
  lat: 34.54148015
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fd56a137cb1d5cc01b9bc2ef4b4541408ce3761ecb1d5cc0c4e0ab6752454140c6c4419dcd1d5cc0ca13ad815245414037386cb6cd1d5cc021cec3094c454140fd56a137cb1d5cc01b9bc2ef4b454140
  bbox:
  - -112.4656807
  - 34.5413799
  - -112.4655224
  - 34.5415804
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003230 — Gage/Murphy House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge; stage-5 fix candidate (see Model section). Judge scores in JUDGE.md are pre-fix.

## Evidence (nomination text read; Photos PDF viewed)

1895 Classical Revival influence, 2.5-story wood frame asymmetrical, original plan about 60x40ft, hipped roof with many dormers (later except convex dormer over old main entry), second-story porch deck enclosed, classical detailing, semicircular solarium on east side. Photos PDF viewed. Evidence quality: Arizona State Historic Property Inventory form (short physical description, no separate Section 7) plus one B&W nomination photo sheet viewed; colours therefore inferred from material descriptions (white/cream clapboard or stucco, red brick, stone, dark shingle roofs), not from colour photography. Mapillary not used — NPS text/photos sufficient for form; identity gaps flagged below.

## Match decision

Chosen 566cc23a (score 18.8, dist 21.2m, area 304.9m2, 22.2m street frontage x 14.5m deep vs 60x40ft plus porch/solarium, east side S Alarcon = odd 105, south of corner). Nearest 09130667 assigned to Head House 309 E Gurley (corner, north frontage); duplicate GERS resolved by corner/address order, identity_held both. Chosen GERS `566cc23a-e110-4abe-be87-dc5cc22b69fc` v3, score 18.8, dist 21.2 m, area 304.9 m², sources OpenStreetMap, Microsoft ML Buildings. Next candidate 09130667-ae54-435f-88c1-0ab30be042e3 score 28.7 dist 11.3m area 160.5m2.
Anchor = footprint ring vertex-mean (-112.46560155, 34.54148015), never the NRHP point (-112.46578285799995, 34.54175034300005).
Frame W=22.16 m (front) x D=14.52 m (depth), front at +v, ANG=90°.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof form per nomination/photo (see sculpt.py stage-1 comments); cross-gables/turrets/towers modelled as separate legible masses where documented, not collapsed into the main roof.
2. Openings/features: bay rhythm, doors/windows placed on the modelled main/porch walls inset from the footprint bbox where a porch strip occupies the front; defining features (porch, turret, tower, dormers, solarium, pilasters, quoins, Gothic/Palladian windows) as documented. Chimneys/dormers only where text or photo evidences them.
3. Refinement: porch columns/rails/roofs attached to front walls, bands/string courses, steps, signage bands without lettering.

Palette WALL=[0.92, 0.9, 0.84, 1] ROOF=[0.3, 0.28, 0.27, 1] ACCENT=[0.16, 0.2, 0.24, 1] texture=clapboard — material-based, not generic tan. Heights eave 6.8 m / total 9.8 m from nomination stories/form and photo proportion.
Gaps/inference: unseen elevations follow documented rhythm; exact window counts on side/rear elevations, colour shades, and any feature position not fixed by the single photo are inference, flagged here and in held_reason. Identity confidence is as stated in the match decision.

Stage 5 fix (awaiting re-judge): modelled block shrunk to documented ~60ft frontage (18.3m), total depth 13.2m incl enclosed porch/solarium; enclosed porch deck rail, classical columns/capitals and bands strengthened; solarium windows added on its curved face; dormers unchanged at three evidenced. Duplicate-GERS identity still held.

## Judge reviews

# Judge — 78003230 Gage/Murphy House (Yavapai, Arizona)

Independent judge (did not sculpt), tranche az5-1. Evidence: nomination Text + Photos PDFs from cache-az5-1 (Arizona State Historic Property Inventory form, short physical description, one B&W photo sheet; colours inferred from materials, not colour photography). Candidate rendered with pipeline/render_gltf_png.py plus an opposite-corner render so front and rear/side elevations were both inspected. Note: the render ignores the wall baseColorTexture, so walls appear tan in renders; materials scored from sculpt.py palette/texture, not render colour. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: footprint frontage/area oversize vs 60x40ft original plan, with duplicate-GERS corner identity unresolved
footprintProblem: too-big

## Critique
Nomination: 2.5-story asymmetrical, original ~60x40ft, hipped roof with many dormers (convex dormer over old entry), enclosed second-story porch deck, classical detailing, semicircular east solarium. Render has hip roof, dormers and a prominent semicircular solarium and regular front windows. But 22.2m frontage/304.9m2 is well beyond 18.3x12.2m plus porch/solarium, enclosed porch deck/classical detail weak, and identity_held duplicate-corner assignment with Head House.

## Regression / detail check
Dormers/solarium are evidenced silhouette features; windows regular. Do not add dormers beyond photo count in a fix.


## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination physical description (Arizona State Historic Property Inventory form, no separate Section 7) + B&W photo from cache-az5-1; candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered standard + opposite-corner and compared with rounds/stage-3.gltf in both views. Renderer is tan/texture-blind (wall baseColorTexture ignored), so materials scored from sculpt.py palette/README texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: duplicate-GERS corner identity unresolved and footprint frontage/area oversize vs the 60x40ft original plan
footprintProblem: too-big

### Critique
Fix verified: block shrunk to ~60ft frontage, enclosed second-storey porch deck rail, classical columns/bands and solarium glazing strengthened; hip roof, dormers and semicircular east solarium match nomination, white clapboard palette (0.92/0.90/0.84) plausible, renderer texture-blind. Model quality alone is at pass level, but honest identity cap applies: duplicate-GERS corner assignment with Head House is unresolved and the 22.2m/304.9m2 footprint remains well beyond 18.3x12.2m plus porch/solarium, so footprint fit is 2.5 and the verdict is HELD despite the mean.

### Regression / detail check
Regression/detail: dormer count unchanged at the evidenced three, solarium retained, windows regular, no floating openings or invented ornament vs stage-3. No black-band defect beyond dark roof/accent materials.
