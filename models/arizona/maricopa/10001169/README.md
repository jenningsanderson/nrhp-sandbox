---
nrhp_ref: '10001169'
name: Jacobs, Judge Fred C., House
state: arizona
county: maricopa
city: Phoenix
address: 6224 N Central Ave
gers_id: 64c00745-225d-4451-ac32-9642f74d04b1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07429933
lat: 33.52820633
eave_height_m: 6.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001169.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001169.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001169
sculpt: sculpt.py
anchor:
  lon: -112.07429933
  lat: 33.52820633
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000fca078dfc2045cc0b558e59d9ec34040aea70cd2c2045cc02e6ddd729ac340409de62ed3c0045cc0f8e351859ac34040f1e489d6c0045cc039155fa39bc34040688e5143c0045cc0b69267a89bc340406289624dc0045cc0fc4c62b59ec34040fca078dfc2045cc0b558e59d9ec34040
  bbox:
  - -112.0743941
  - 33.5281509
  - -112.0742348
  - 33.5282809
publishable: false
footprint_problem: none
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

# 10001169 — Jacobs, Judge Fred C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Judge Fred Jacobs House 1928 Mediterranean Revival, Section 7 read: two-story stucco adobe, low-pitch deck-on-hip rounded clay tile roof wide eaves, cast-stone turret with recessed arched entry + arched stained-glass windows, flat castellated wing, chimneys south wall + SE hip, balcony. NRHP point offset 32m east; footprint aligns with 6234 N Central neighbour frontage, sequential address convergence.

## Match decision

Chosen GERS `64c00745-225d-4451-ac32-9642f74d04b1` v2, score 7.7, dist 32.3 m,
area 192.5 m². score 7.7 dist 32.3m but reassigned by convergence: same Central Ave frontage line as 6234 neighbour 50m north, 192m2 fits 4000sqft two-story; identity_held offset point
Anchor = footprint ring vertex-mean (-112.07429933, 33.52820633), never the NRHP point [-112.07389533499997, 33.52812152100006].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 6.0 m / total 8.0 m. Palette wall [0.9, 0.84, 0.74, 1], roof [0.64, 0.34, 0.24, 1], texture stucco;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): turret rebuilt single-storey castellated (flat turret roof, merlon rim, no cone tower), recessed arched entry and arched stained-glass windows in the turret, wing castellations and balcony rail in wood tone. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 10001169 Jacobs, Judge Fred C., House

Scores: 2.5/2.5/2/3.5/2.5 = 2.60
Verdict: HELD
Largest discrepancy: single-storey castellated turret entrance modelled as 6.6m turret with cone roof to 8m; entry/stained glass not in turret
footprintProblem: none

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
Real Section 7: 1928 Mediterranean Revival two-storey stucco adobe, low deck-on-hip rounded clay tile wide eaves, single-storey wing with castellation-topped cast-stone turret entrance recessed arched door stained-glass fanlight flanked arched stained-glass windows, turret roof accessed from second floor, flat castellated wing, chimneys, balcony. Renders; renderer ignores stucco TEXTURE, tile roof shown.

## Critique
Massing: hip main plausible but turret height/cone invents tower silhouette. Openings: arch door/windows on main east wall, none on turret, bowtie. Features: castellations on wing not turret, balcony rail, chimneys. Materials: stucco/tile palette good. Footprint: reassigned offset-point identity_held cap; turret overhangs east fp, modelled bbox otherwise close.

## Regression / detail check
Regression/detail: defining turret misread — statue-vs-spire class silhouette error; accent-black rail, roof shards. Script==candidate stage-3. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: reassigned identity_held cap; single-storey castellated turret reads as corner entry rather than clearly round turret
footprintProblem: none

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

Tower silhouette error fixed: turret is single-storey with flat roof slab and castellation merlons, recessed arched entry and arched stained-glass windows at turret, castellated wing, balcony rail, chimneys seated in hip, clean openings front+opposite no bowtie, accent dark glass only, bbox in footprint. Mediterranean hip/tile massing and stucco palette match Section 7, but reassigned offset-point identity caps footprint below pass. Texture ignored.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
