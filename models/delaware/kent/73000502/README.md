---
nrhp_ref: '73000502'
name: Christ Church
state: delaware
county: kent
city: Milford
address: 3rd and Church Sts.
gers_id: 507cca7f-be61-475f-bf19-32c032c9ec65
overture_version: 4
status: held
lon: -75.43166395
lat: 38.91565555
eave_height_m: 5.5
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000502.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000502.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000502
anchor:
  lon: -75.43166395
  lat: 38.91565555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002c8ce3769edb52c0b02605cc32754340fc917deb9edb52c05b029596367543403082c64ca2db52c0f07fec9a35754340607c2cd8a1db52c046a45cd0317543402c8ce3769edb52c0b02605cc32754340
  bbox:
  - -75.431781
  - 38.9155827
  - -75.4315469
  - 38.9157284
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: f3804ca2-0170-4b09-a59d-9a4747e89fc5
  judge_agent: 8d79aab9-92a9-4181-bad0-7c905fbc29dd
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000502 — Christ Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos pp.3 (west front + tower),5 (south side). 'rectangular nave with side aisles, an east altar... sacristy to the northeast, a chancel to the east, a square tower to the southeast, and an entry porch to the southwest... large triple-lancet Gothic window... in the west wall... brick laid in English garden-wall bond. On the north and south walls the lancet windows are set in pairs; a triple lancet window graces the east wall... sandal belt courses... Shallow buttresses occur on the tower and entry'. Photos: steep nave gable, pyramid-spired tower with cross, louvered belfry lancets, paired side lancets.

## Match decision

Top candidate accepted: score 35.1, dist 4.9 m, 236.5 m2 rectangle 18.2x13.0 m. No Overture name; identity by proximity to NRHP point at 3rd/Church + church-scale rectangle. Rectangle is a simplified merged outline (nave+aisles+chancel+tower+porch); decomposed within it: nave north, south aisle, SW entry porch, SE tower, east chancel. Internal divisions inferred - flagged. Second candidate (75.7 m2, 10 m) rejected as too small for the whole church.
Chosen GERS 507cca7f-be61-475f-bf19-32c032c9ec65 v4, score 35.1, dist 4.9 m,
area 236.5 m2, Overture height 5.590208530426025, name None,
evidence ['dist 4.9m']. NRHP point [-75.43149025799994, 38.91560883600005] (never the anchor).
Anchor = footprint ring vertex-mean (-75.43166395, 38.91565555), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/buttresses/chimneys/dormers/portico as documented.

Heights: eave 5.5 m, total 16.2 m. Nave eave 5.5 m, ridge 10.0 m; tower walls 11.0 m, pyramid spire 15.2 m, cross 16.2 m from Photos pp.3,5 proportions. Overture height 5.59 m approx nave eave only.
Unseen elevations follow the documented bay rhythm; inferred divisions are
labelled in the sculpt.py docstring and match decision above.

## Stage 5 (fix round)
Judge HELD 3.2, largest discrepancy: full merged rectangle filled with tall nave wall running the full north side, no stepped north aisle, west front one broad gable wall. Fix: nave narrowed to v −3..3 m with stepped lower aisles both sides (north aisle added at 3.8 m eave with shed roof, matching south aisle; NE sacristy at aisle height, east chancel stepped separately), so the west front now reads as nave gable flanked by lower aisle walls per Sec.7 side aisles and Photo p.3. Related deductions: west and east triple lancets rebuilt as three separate lights (centre taller); invented regular 5 north pairs replaced by 3 north-aisle pairs matching the 3 south pairs in Photo p.5 (was 4); SE tower slimmed 5.1×5.0→4.5×4.5 m. Regression check: lancet regularity preserved, spire/cross silhouette unchanged, no unevidenced ornament; identity/footprint remain probable/merged as before. Render viewed vs Photos pp.3,5 (cache-K3); candidate == rounds/stage-5.gltf verified by cmp.

## Judge reviews

# Judge — 73000502 Christ Church (independent, did not sculpt)

Final scores: 3.0/3.5/3.5/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Model fills the full 18.2x13.0 m merged rectangle with an inferred decomposition — the tall nave wall runs the full north side with no stepped north aisle, so the west front reads as one broad gable wall instead of nave flanked by lower aisles.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: probable, not proven — match score only 35.1 at 4.9 m, no point-in-footprint and no Overture name; identity rests on proximity to the NRHP point at 3rd/Church Sts. plus church-scale rectangle, with the 75.7 m2 alternative rejected as too small. Form is recognisably this church: steep nave gable, square SE tower with pyramid spire and cross (not a finial/statue error), louvered belfry lancets, paired side lancets, belt courses, shallow buttresses, brick/slate palette (wall texture not shown by the flat renderer). Deductions: west and east triple-lancets are single wide Gothic shapes, not triple lights; south aisle has 4 lancet pairs and the unseen north wall an invented regular 5 pairs (photo south side shows fewer); tower block (5.1x5.0 m) is bulky against the nave; chancel/sacristy/porch divisions inside the rectangle are inferred. Openings are regular — no regression — but regularity on unseen elevations is assumed, not evidenced. Held on footprint fit and mean; a rematch/identity check against a tighter footprint would help more than ornament.

## Re-judge (stage 5, KR2, separate judge, did not sculpt/fix)
Re-judge scores: 3.5/4.0/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Model still fills the full 18.2x13.0 m merged rectangle with inferred nave/aisle/chancel/sacristy/tower divisions; identity/footprint remain probable, not proven.
footprintProblem: merged
Justification: Stage-5 fix verified in fresh render (candidate == stage-5) vs stage-3 and Photos pp.3,5: nave narrowed with stepped lower aisles both sides so west front reads as nave gable flanked by lower aisle walls, west/east triple lancets rebuilt as three lights (centre taller), side pairs now 3 south + 3 north matching Photo p.5, SE tower slimmed to 4.5x4.5 m. No regression: lancet regularity preserved, pyramid spire with cross (not finial/statue) and louvered belfry, belt courses and shallow buttresses unchanged. Massing/roof 3.5, openings/bays 4.0, features 3.5, materials/color 3.5 (brick/slate), footprint fit 2.5 — unchanged merged-rectangle problem, no Overture name, match score 35.1 at 4.9 m, no point-in-footprint. Identity probable by proximity at 3rd/Church Sts. plus church-scale rectangle and recognisable form. HELD on footprint fit <3 and mean <3.5; a rematch/identity check against a tighter footprint would help more than further ornament.
