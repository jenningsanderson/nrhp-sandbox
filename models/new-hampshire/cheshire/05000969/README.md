---
nrhp_ref: 05000969
name: Colony House
state: new-hampshire
county: cheshire
city: Keene
address: 104 West St.
gers_id: 108a2d44-4d3a-42b0-ae78-72e67e87f9cb
overture_version: 2
status: held
lon: -72.28146699999999
lat: 42.93488295
eave_height_m: 6.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000969.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000969.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000969
sculpt: sculpt.py
anchor:
  lon: -72.28146699999999
  lat: 42.93488295
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000fdfe2845061252c0b0d870a2a7774540b2762513011252c062218491a87745403b5a304c011252c079cdab3aab774540cfceb3a3021252c0736c98fcaa7745404647cdb2021252c049d345afab774540dabb500a041252c0d8310972ab774540bc4681f4031252c09d33fd6daa774540dfe57d77061252c062ed39faa9774540fdfe2845061252c0b0d870a2a7774540
  bbox:
  - -72.2816447
  - 42.9348033
  - -72.2813156
  - 42.9349269
publishable: false
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-0): Chosen nearest 108a2d44 score27.2
  dist12.8m area235m2 at SE corner West/School; 400m2 candidate north and 202m2 candidate
  south rejected as farther/larger-or-split neighbours, but OSM split of main/wings
  unresolved - identity_held. Model compressed into... footprint fit 2 (JUDGE, mean
  3.00 HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-0): Chosen nearest 108a2d44
    score27.2 dist12.8m area235m2 at SE corner West/School; 400m2 candidate north
    and 202m2 candidate south rejected as farther/larger-or-split neighbours, but
    OSM split of main/wings unresolved - identity_held. Model compressed into... footprint
    fit 2 (JUDGE, mean 3.00 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000969 — Colony House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence (read/seen)

NPS Text Section 7 read + Photos PDF p.1 viewed: 1819 Federal 2-story brick hip-roof, 3x3-bay main block, north 3-bay sidehall front entry in eastern bay with fanlight/sidelights under shallow Doric portico with triglyphs, Palladian window above entry, 6/6 sash sandstone sills, slate roofs copper porch roofs, two tall interior end chimneys at rear corners of main block, 1819 kitchen wing rear (south) + c.1900 brick service wing, hipped dormer rear slope. Main block about 30x40ft (SAH).

## Match decision

Chosen nearest 108a2d44 score27.2 dist12.8m area235m2 at SE corner West/School; 400m2 candidate north and 202m2 candidate south rejected as farther/larger-or-split neighbours, but OSM split of main/wings unresolved - identity_held. Model compressed into chosen E-W footprint: main block east, wings west (rear compressed). Identity: assumptive identity_held (nearest <=25m, split-footprint ambiguity). Chosen GERS `108a2d44-4d3a-42b0-ae78-72e67e87f9cb` v2,
score 27.2, dist 12.8 m, area 234.9 m², sources
OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-72.2814670, 42.9348830), never the NRHP point
(-72.28179275299993, 42.93480336600004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis at 0° from east, roof
   forms per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence; unseen
   elevations follow the documented rhythm.
3. Refinement: cornices/bands, chimneys, porch/portico/tower/steps as
   documented; lettering not modelled.

Heights eave 6.6 m / total 8.8 m. Eave 6.6m/total 8.8m from 2-story Federal form + photo proportion; no Overture height used.

Stage 5 (fix, = candidate): main block at nomination size east/north, kitchen wing stepped south (rear) and service wing lowered west instead of equal-height E-W bar; east two-bay porch added, tall brick rear-corner chimneys, wing windows sparse north/west with blind south rear, rear dormer. Footprint split/identity still held -- re-plan is inside the chosen footprint, not a rematch.

## Judge reviews

# Judge review — 05000969 Colony House
Judge agent: separate judge (df83f92b-be6f-4e93-af26-228412b29af8)
Final scores: 2/3/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Kitchen/service wings are rotated to run west as an equal-height bar instead of extending south (rear) from the 3x3-bay main block — re-plan or rematch the split footprint.
footprintProblem: fragment
North 3-bay sidehall front, eastern entry portico, Palladian/arch window above and brick/slate palette match Section 7 and the photo.
But the chosen footprint is an unresolved OSM split (score 27.2, identity_held) and the model compresses rear wings into the E-W outline, falsifying the plan.
East two-bay porch, copper porch roofs and rear blind elevation are missing; wing windows are invented regular rows on both long sides.
Chimneys are pale/trim-like rather than tall brick at the main block rear corners.

## Re-judge after stage 5
Re-judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Wing chain still steps west inside the split footprint instead of kitchen-then-service extending south from the main block's rear — rematch/re-plan; identity remains identity_held (score 27.2).
footprintProblem: fragment
Improvement vs prior 2.80: stepped lower wings, east two-bay porch, tall brick rear-corner chimneys, sparse wing windows with blind south rear; no window-regularity regression.
Still wrong in detail: east porch sits on the main block not the kitchen wing, dormer is on the main south slope not the service-wing rear slope, and porch roofs remain slate-coloured, not copper.
