---
nrhp_ref: 87002174
name: Peery Apartments
state: utah
county: weber
city: Ogden
address: 2461 Adams Ave.
gers_id: e6d58185-43b1-4bb2-976f-dacd7e73d51c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.96803232
lat: 41.22113257
eave_height_m: 11.4
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002174.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002174.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002174
anchor:
  lon: -111.96803232
  lat: 41.22113257
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000290000007e665aacf2fd5bc0769f88ea529c44400070ecd9f3fd5bc01d9c3ef1529c4440608f2edbf3fd5bc02f4fe78a529c444017c38b74f5fd5bc0948a2194529c4440e222f774f5fd5bc0a066ed5b529c44407cb60e0ef6fd5bc0f464485f529c44409a14d511f6fd5bc09b6736d9509c44405fa0ff79f5fd5bc04869dbd5509c44405fa0ff79f5fd5bc06cb587bd509c4440c482b174f4fd5bc0ef377fb8509c4440b961ca76f4fd5bc0d1ae42ca4f9c4440b8d15b97f5fd5bc04e2c4bcf4f9c444041704b9af5fd5bc08445459c4e9c4440dcdb8882f4fd5bc0730866964e9c44409b1a0d85f4fd5bc0b58762974d9c4440354f649cf5fd5bc032056b9c4d9c4440f38de89ef5fd5bc06e23545f4c9c4440e8fc6f80f4fd5bc0f1a54b5a4c9c4440127c1d82f4fd5bc0b0d062844b9c4440e2390087f5fd5bc02d4e6b894b9c4440ac996b87f5fd5bc03325485b4b9c44407ccd1720f6fd5bc0f163cc5d4b9c4440056c0723f6fd5bc08124ecdb499c44402917748cf5fd5bc0c2e567d9499c4440f376df8cf5fd5bc081f6d9b7499c44408925e5eef3fd5bc0453a4db0499c44401ee5bbeff3fd5bc07534b33b499c4440c571e0d5f2fd5bc0f8b6aa36499c444066529ed4f2fd5bc034fd6daa499c44409047156af2fd5bc075bee9a7499c44403d49ba66f2fd5bc080f0a1444b9c4440c55ad7c3f2fd5bc0aa6f4f464b9c44409cdb29c2f2fd5bc01596d3f94b9c4440843d377ef2fd5bc0eb1626f84b9c44408a422674f2fd5bc0bfcd870c509c44403084f7b0f2fd5bc0e94c350e509c4440d164b5aff2fd5bc08f0134a5509c44408a141450f2fd5bc0d1c2afa2509c4440d7f6764bf2fd5bc01de4f560529c4440a8e507aef2fd5bc0dc227a63529c44407e665aacf2fd5bc0769f88ea529c4440
  bbox:
  - -111.9681625366211
  - 41.220977783203125
  - -111.96791076660156
  - 41.221282958984375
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

# 87002174 — Peery Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1909-10 Peery: 3-story Prairie brick + basement flat roof sandstone foundation, variegated rectangle central protruding front extension flanked by sun porches, four rear wings/light wells, eaves project 3 ft front/sides, flat-arched double-hung/tri-part Chicago windows small-paned upper sash, porch slats/square columns, polychrome brick first floor + undulating band below cornice, PEERY tile panel (lettering not modelled). Photo p.1: west front sun-porch shafts, deep eaves.

## Match decision

Top candidate 174 m2 class=carport rejected; reassigned to 467 m2/21x34 m class=apartments 3-floor trace 12 m east converging with 3-story Peery plan; identity_held.
Anchor = footprint ring vertex-mean (-111.96803232, 41.22113257),
never the NRHP point [-111.96829335799998, 41.22103802200007]. Footprint 471 m2,
Overture version 2, sources ['OpenStreetMap'], name None,
height None, floors 3. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 11.4 m, total 12.9 m. 3 stories + raised basement eave 11.4, cornice 11.950000000000001, chimney 12.9; flat roof flat.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

two west sun-porch shafts deepened with square columns/slats and tri-part windows, central front extension with door, ~3-ft eaves with brackets, polychrome + undulating bands; black base softened to sandstone trim; duplicate west rows removed. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 87002174 Peery Apartments (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Sun-porch shafts and 3-ft projecting eaves weak; polychrome/undulating brick bands absent, black base too strong
footprintProblem: unsure-match
Fix instructions: Deepen eaves, project sun porches with slats/columns, add polychrome bands, soften base
Identity-held: reassigned trace; stays HELD.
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
Largest discrepancy: Identity unproven; polychrome/undulating brick bands and porch slats/columns simplified, rear sparse
footprintProblem: unsure-match
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Sun-porch shafts, projecting eaves, central extension and front window gangs now present; black base softened vs stage3. Wall texture 0.60/0.35/0.28 brick plausible. Regression: porches/eaves added (2140->3082 tris), openings regular; identity-held stays HELD.
