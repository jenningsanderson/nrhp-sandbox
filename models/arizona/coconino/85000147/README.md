---
nrhp_ref: '85000147'
name: La Iglesia Metodista Mexicana, El Divino Redentor
state: arizona
county: coconino
city: Flagstaff
address: 319 S. San Francisco St.
gers_id: f355262b-6cdc-47d1-a91c-913c816f99a3
overture_version: 2
status: finished
held_reason: null
lon: -111.649991075
lat: 35.192756375
eave_height_m: 4.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000147.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000147.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000147
sculpt: sculpt.py
anchor:
  lon: -111.649991075
  lat: 35.192756375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dc77561c98e95bc05aaec8f9ac984140528b77369ae95bc0a112d731ae984140cfc0c8cb9ae95bc0e469f981ab984140230d13b298e95bc008461449aa984140dc77561c98e95bc05aaec8f9ac984140
  bbox:
  - -111.650073
  - 35.1926967
  - -111.6499091
  - 35.192816
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000147 — La Iglesia Metodista Mexicana, El Divino Redentor

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `rounds/stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent re-judge after stage-5 fix; stage-3 judge mean 3.40 (see JUDGE.md).

## Evidence

Section 7 + Photos viewed: 1891 one-story vernacular Gothic Revival wood church (moved 1925, tower lowered), east front, squat bell tower at southeast corner with entry at its base (double doors, round-arched fanlight, rectangular louver above and on south side, gable cap on exposed trusses), double Gothic-arched window right of entry, three Gothic windows each north/south, wood-shake gable roof, shiplap/asbestos-shingle siding, volcanic-rock foundation, concrete steps with pipe railings, sign board over entry, small chimney at northeast roof corner.

## Match decision

Chosen GERS `f355262b-6cdc-47d1-a91c-913c816f99a3` v2, score 34.3, dist 5.7 m,
area 119.2 m², margin 8.3 over next candidate, sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.649991075, 35.192756375), never the NRHP point (-111.65010261299994, 35.19281943300007).
Identity/held flags: awaiting independent judge

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.5×12.0 m modelled block centred
   (OU,OV)=(0.0,0.0) in footprint frame, front (+v) azimuth 90°,
   roof form per evidence (cross-gable kept legible where documented).
2. Openings/features: bay rhythm, doors/windows on modelled walls only
   (never bbox), porches attached to modelled front wall.
3. Refinement: documented bands/brackets/chimneys/dormers/signage only;
   no unevidenced chimneys/dormers; lettering not modelled.

5. Fix round (az6-1, stage-5 = candidate): block shrunk 10.5x13.5m (141.8m2) -> 9.5x12.0m (114m2, within 119.2m2 footprint) centred; SE bell tower widened/projected 1.2m to anchor east front, cap lowered to stated total 7.8m (was 8.3m), louver slats added; volcanic-rock foundation in roof-brown, sign board plain trim no lettering. Dark-glass accent, regular panes, panelized walls/gable roofs vs painter shards, attached porches, no detached/black bands or unevidenced chimneys/dormers/signage. Regression vs stage-3: opening regularity/bay rhythm retained or regularised, silhouette features checked against evidence; render-checked stage-3 vs stage-5. Awaiting independent re-judge.

Heights eave 4.6 m / total 7.8 m from documented stories/form
and photo proportion. Wall/roof/accent palette and clapboard texture from
evidence materials (not generic tan). Gaps/inference flagged in held_reason;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 85000147 (az6-1, separate critical judge, never sculptor)

Scores: 3/4/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: modelled block 10.5x13.5 m (141.8 m2) overshoots the 119.2 m2 footprint, and the squat SE bell tower (cap to 8.3 m vs stated total 7.8 m) sits recessed behind the nave roof in render rather than anchoring the east front
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py. Renderer is tan/texture-blind; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Gothic openings are right in count/kind (double front window, three per side), tower entry with fanlight, louvers, sign board, steps and NE chimney all modelled. Clapboard palette plausible; volcanic-rock foundation only an accent band. Steep nave gable matches photo, but tower proportion/placement and oversize block hold it below bar.

Regression/detail check: Gothic window rhythm regular, no invented dormers; signage board present without lettering (correct). Silhouette: tower cap is gabled per evidence, not a spire.

## Re-judge after stage-5 fix (az6-1, separate critical judge, never sculptor/fixer)

Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: volcanic-rock foundation is only a brown accent band and tower louvers/sign board remain coarse (plain, no lettering)
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf and rounds/stage-3.gltf renders via pipeline/render_gltf_png.py. Renderer is texture-blind/painter-sharded; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Block shrunk to 9.5x12.0 m (114 m2, within 119.2 m2 footprint, fixing prior too-big), SE bell tower widened/projected to anchor east front with cap at stated 7.8 m total, louver slats, steps, sign board, NE chimney. Double front Gothic window and three Gothic windows per side match Section 7/photos; clapboard palette plausible.

Regression/detail check: No regression vs stage-3: Gothic rhythm regular, tower cap gabled not a spire, no invented dormer; signage plain without lettering is correct.
