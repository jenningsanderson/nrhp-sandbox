---
nrhp_ref: 87002173
name: McGregor Apartments
state: utah
county: weber
city: Ogden
address: 802--810 Twenty-fifth St.
gers_id: 71504842-b7db-495f-8444-2f942a8f9db7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.95897973
lat: 41.22083062
eave_height_m: 10.8
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002173.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002173.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002173
anchor:
  lon: -111.95897973
  lat: 41.22083062
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007d68d59d5dfd5bc02f7ab82e469c4440bc00a02f62fd5bc0f4eb3d4b469c4440e07a5e3b62fd5bc0263acb2c429c4440d68228a95dfd5bc0cc086f0f429c44407d68d59d5dfd5bc02f7ab82e469c4440
  bbox:
  - -111.95912170410156
  - 41.22076416015625
  - -111.95882415771484
  - 41.22090148925781
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 2e2a0acc-af86-4629-b690-cbd857830822
  judge_agent: b6c8ebfd-3a9f-4fd7-a530-cece8b1522ee
  fix_agent: 287c2f6d-46e4-4ff3-91de-d89a9242a0f6
  rejudge_agent: c002a6a4-c9bd-4980-b54e-10cf71e48603
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002173 — McGregor Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1924-26 McGregor complex of three detached 3-story (+basement) brick flat-roof buildings, Prairie motifs: northern rectangular narrow side to Monroe 24 units; southern horizontal block two vestibules on 25th St facade; eastern horizontal block two vestibules to alley; two-color striated brick, pilasters with cast-stone Prairie motifs, tile entry surrounds, broad eave/cornice, flat-arched tri-part casements. Photo p.1: southern block on 25th + eastern/northern blocks behind. All three blocks modelled from their traces; garages demolished.

## Match decision

Overlapping point-in traces 127/147 m2 rejected as partial splits; matched GERS is southern apartments trace 325 m2/25x15 m, northern/eastern blocks added from adjacent traces 59efce08/c6fe1702 at documented complex positions; identity_held for complex/split traces.
Anchor = footprint ring vertex-mean (-111.95897973, 41.22083062),
never the NRHP point [-111.95898644799996, 41.220935577000034]. Footprint 327 m2,
Overture version 2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
height 5.7974629402160645, floors None. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 10.8 m, total 12.3 m. 3 stories + basement eave 10.8 all blocks, cornice 11.35, chimney 12.3.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

northern/eastern/southern blocks windowed on all elevations; two southern vestibules with tile surrounds and two eastern alley vestibules; Prairie pilasters with motif caps and trim bands on all three blocks. Complex traces still unproven. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 87002173 McGregor Apartments (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Three blocks present but northern/eastern elevations largely blank; vestibules/Prairie pilasters absent
footprintProblem: unsure-match
Fix instructions: Window all three blocks, add two vestibules per southern/eastern block, pilaster motifs; prove complex traces
Identity-held: complex/split traces; stays HELD.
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

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Complex trace identity unproven; Prairie pilaster motifs/vestibule detail thin and some elevations still plain
footprintProblem: unsure-match
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Three detached 3-story blocks now windowed on southern/eastern/northern elevations with vestibule entries (az315/iso), correcting blank stage3 blocks. Wall texture 0.60/0.35/0.28 striated brick approximated. Regression: windows/vestibules added (2800->5636 tris), grids regular; identity-held stays HELD.
