---
nrhp_ref: 85003200
name: Browning Apartments
state: utah
county: weber
city: Ogden
address: 2703 Washington Blvd.
gers_id: fb364295-78f1-45bd-b26e-437352269f3b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.97091698
lat: 41.2162
eave_height_m: 11.8
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003200.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003200.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003200
anchor:
  lon: -111.97091698
  lat: 41.2162
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d00000070f5526724fe5bc017235c12b19b4440e17cea5825fe5bc06a21b715b19b4440ffdab05c25fe5bc006627e13af9b4440ff95952625fe5bc071a2a712af9b44409a71642f25fe5bc020feabd8a99b44404cd41c6a25fe5bc0b5bd82d9a99b44409fd2776d25fe5bc0d4ae53f6a79b444017201b9224fe5bc080b0f8f2a79b4440a079ef5e24fe5bc02d0ec237a89b44400b19d9df23fe5bc02d0ec237a89b44406bf3ffaa23fe5bc02765f789a89b4440660b523a22fe5bc0eba86a82a89b4440a7cccd3722fe5bc06263038ea99b4440cae7cbc122fe5bc0b5615e91a99b4440a1681ec022fe5bc0674e4d38aa9b444060ef593222fe5bc01450f234aa9b4440a1b0d52f22fe5bc0f045c549ab9b4440d608b3bf22fe5bc04344204dab9b4440598baaba22fe5bc04e2e217aad9b44408f73f62922fe5bc0fb2fc676ad9b444006d5062722fe5bc053a3a190ae9b44407dee5fb422fe5bc0a7a1fc93ae9b44401ecf1db322fe5bc05f93da30af9b4440a7b5c42522fe5bc00c957f2daf9b4440e976402322fe5bc0cf76966ab09b44401de38a8b23fe5bc00b332372b09b4440418b5bbb23fe5bc0058a58c4b09b4440350bb43b24fe5bc01dcc26c0b09b444070f5526724fe5bc017235c12b19b4440
  bbox:
  - -111.9710464477539
  - 41.21605682373047
  - -111.97083282470703
  - 41.21634292602539
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 2e2a0acc-af86-4629-b690-cbd857830822
  judge_agent: b6c8ebfd-3a9f-4fd7-a530-cece8b1522ee
  fix_agent: 287c2f6d-46e4-4ff3-91de-d89a9242a0f6
  rejudge_agent: c002a6a4-c9bd-4980-b54e-10cf71e48603
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003200 — Browning Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1916 Browning Apartments, Prairie Style: 3-story brick + half basement, rectangular, broad eastern facade front, 8-bay symmetrical facade, full-height projecting porches framing two entrances, wide overhanging cornice, dark brick band lower quarter, projecting sun parlors with geometric leaded glass, telescoping side bays widening to rear. Photo p.1: east front, four porch/sun-parlor shafts, deep cornice.

## Match decision

Nearest 6.5 m score 33.5 (<34, assumptive), margin 6.8, 413 m2/18x32 m, 4 floors, class apartments converging with broad-east-facade plan; identity_held.
Anchor = footprint ring vertex-mean (-111.97091698, 41.2162),
never the NRHP point [-111.97108433099999, 41.21615030800007]. Footprint 416 m2,
Overture version 4, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
height 7.138305187225342, floors 4. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 11.8 m, total 12.4 m. 3 stories + half basement eave 11.8, cornice 12.4; Overture h 7.14 ML below eave, floors=4.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

four east porch/sun-parlor shafts projected full scale with light piers, leaded windows + mullions, spandrel panels, deeper cornice, entrance surrounds/steps; main-wall bays moved back between shafts; dark base band shortened. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 85003200 Browning Apartments (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Four full-height porch/sun-parlor shafts that define the facade are absent; black base band too tall
footprintProblem: unsure-match
Fix instructions: Project four shafts with leaded-glass sun parlors, soften dark base to documented brick band, deepen cornice
Identity-held: score 33.5 assumptive; stays HELD.
Regression check: candidate = stage-3 (identical triangle count); stage1->2->3 added openings/features without removing massing. Window/bay regularity checked in az45/225 renders - no irregular overlapping openings beyond panelisation. Silhouette details checked against photo/Section 7 (see largest discrepancy).

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Rendered rounds/stage-5.gltf
(candidate.gltf identical) at azimuths 0/45/135/225/315 plus stage-3 az45 for
regression, compared with cache-ut16 nomination photo and Section 7 text.
Painter artifacts distinguished from geometry: flat renderer ignores embedded
wall texture (cream walls), dark flat-roof planes dominate elevation projections,
and window quads show bowtie triangulation outlines; materials scored from
glTF palette (wall texture mean, roof/trim/accent factors). Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Identity-held stays HELD unless proven.

Re-judge scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Identity unproven (assumptive trace); leaded-glass sun-parlor detail and telescoping side bays still simplified
footprintProblem: unsure-match
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Four full-height porch/sun-parlor shafts with columns now frame the broad 8-bay facade as documented, wide cornice and dark base band present, windows dense and regular. Wall texture 0.60/0.35/0.28 brick; black base is geometry, not painter. Regression: shafts added stage3->5 (2436->3620 tris), no openings irregularised; identity-held stays HELD despite improved geometry.
