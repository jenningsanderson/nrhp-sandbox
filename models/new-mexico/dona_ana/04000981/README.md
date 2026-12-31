---
nrhp_ref: 04000981
name: Branigan, Thomas, Memorial Library
state: new-mexico
county: dona_ana
city: Las Cruces
address: 106 W. Hadley St.
gers_id: 6e943b7c-ed2d-4387-bbd2-2cf70ae0672d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.78030122
lat: 32.31455905
eave_height_m: 4.2
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000981.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000981.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000981
sculpt: sculpt.py
anchor:
  lon: -106.78030122
  lat: 32.31455905
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006cf8cc48f3b15ac0a433d53840284040b5fb5580efb15ac05740a19e3e28404098a02bb6eeb15ac0ae179ef243284040a90881a6efb15ac09c64f55844284040a9ac5c5eefb15ac0a6f2d13d4628404019a1e936f2b15ac09a588572472840406cf8cc48f3b15ac0a433d53840284040
  bbox:
  - -106.7804739
  - 32.314411
  - -106.7801948
  - 32.3146804
publishable: false
footprint_problem: split
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000981 — Branigan, Thomas, Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed. 1935 one-story Spanish-Pueblo Revival library, white stucco over hollow tile, flat roofs and parapets, cubic volumes around a courtyard, central stack-room volume and ornamental bell tower tallest, west lecture wing, east children's/office wing, south facade to Hadley St., courtyard portal with latillas/vigas on six pine columns, deeply recessed metal casements with wood lintels and wrought-iron grates.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

Primary top candidate score 37.1, dist 2.9 m, 516.6 m2 accepted; west wing is the separate 256.9 m2 footprint west across the courtyard, modelled as a second FOOTPRINT. Rejected Overture-named 'Thomas Branigan Memorial Library' 208.5 m northeast (2,490.8 m2): that is the modern library, not the historic Branigan building.
Chosen primary GERS `6e943b7c-ed2d-4387-bbd2-2cf70ae0672d` v2, area 516.6 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-106.78030122, 32.31455905), never the NRHP point (-106.78047077199994, 32.31457240000003).

Additional footprints modelled (same nomination):
- `89eec4fc-57c5-4cef-8381-03ff5c6afd3d` v3, area 256.9 m²

Identity concerns: strong for primary (score/distance); west-wing assignment by position/form across courtyard, flagged.

Footprint problem: split footprint: historic complex is two Overture footprints separated by courtyard; both modelled, anchor on primary.

## Model / stages / palette / heights

Frame: u NNE at 75.9deg (south facade at u=-14.6), v WNW; primary masses u[-14.6,10.6] v[-9.3,13.1], west wing centred near v=34 across courtyard.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 4.2 m / total 9.0 m. Eave 4.2 m (Overture primary height 4.92 m for taller stack volume, modelled 6.5 m), total 9.0 m at bell tower from photo proportion; tower height is inference.
Gaps/inference: courtyard portal simplified; vigas/latillas and iron grates indicated by slab/columns only.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: bell tower rebuilt tall and narrow with steep cap, cross and four arched belfry openings (tallest element, photo scale); white stucco cubic volumes with flat roofs behind parapets replacing brown pyramidal roofs; grouped casements; courtyard portal and viga rows. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

West lecture wing fenestrated on all four sides with grouped casements, door and viga rows (was blank slab); bell tower narrowed and raised (walls 10.4 m, cap 12.45 m) to photo scale; white stucco lightened. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — dona_ana 04000981 Branigan, Thomas, Memorial Library

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/04000981-sheet.jpg, 04000981-render.png) and compared with nomination Section 7 text (cache-nm6/04000981-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/04000981-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 2.5/2/2/2/3 = 2.30
Verdict: HELD
Largest discrepancy: Ornamental bell tower reduced to stub vs tall tower in photos; white stucco flat-parapet cubic volumes rendered beige with brown pyramidal roofs.
footprintProblem: split

## Evidence critique
Split footprint (primary + west wing across courtyard) both modelled, identity strong and modern library correctly rejected. Courtyard portal/vigas token, recessed casements sparse, west wing blank.
- Massing/roof 2.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 2: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 3: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Bell tower rebuilt taller/narrower with cap, cross and arched belfry; white-stucco cubic flat-parapet volumes, grouped casements, courtyard portal/vigas; split west wing remains a blank slab and tower still modest vs photos. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Split west wing blank slab; tower still short of photo scale.
footprintProblem: split

## Re-judge (stage 6)
West lecture wing fenestrated all sides with grouped casements/door/vigas, bell tower narrowed/raised with cap/cross/belfry arches, white-stucco cubic volumes and courtyard portal. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Split west wing remains separated by large gap; tower still modest vs photos.
footprintProblem: split
