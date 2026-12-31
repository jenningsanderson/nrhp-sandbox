---
nrhp_ref: '70000170'
name: Aspendale
state: delaware
county: kent
city: Kenton
address: 1 mi. W of Kenton on DE 300
gers_id: da6d15dc-c8cf-4b11-be74-85c369c9765f
overture_version: 1
status: finished
lon: -75.6868154
lat: 39.22093636666667
eave_height_m: 6.3
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000170.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000170.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000170
anchor:
  lon: -75.6868154
  lat: 39.22093636666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005a03a5b2f2eb52c0b85dc367469c4340e930ba17f3eb52c028c57d9a499c434088da9145f5eb52c00a9865f4489c4340a60a4625f5eb52c0a61aacee479c4340d52c8661f6eb52c01d098f91479c434029cfbc1cf6eb52c0121f8e64459c43405a03a5b2f2eb52c0b85dc367469c4340
  bbox:
  - -75.6869129
  - 39.2208677
  - -75.6866881
  - 39.2209962
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: d7afbbfd-a711-4b89-8432-617b90599456
  judge_agent: 0ecbda97-325c-48ea-8913-30a14f70f219
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000170 — Aspendale

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Two-story brick house, gable roof, twin end chimneys coupled by curtain walls; Flemish-bond N/S facades identical, stuccoed ends, beltcourse at second floor, modillioned cornice; main 36x32 ft, 1.5-story frame wing 20x17 ft on axis at west end; paneled 1st-floor / louvered 2nd-floor shutters, center doors with transoms, short wooden steps (Text Sec.7). Photo p.1 south front: dark frame wing left with tall thin chimney, brick main right.

## Match decision

Top candidate chosen: exact name 'Aspendale', polygon-overlap 1.00, score 55, dist 148.2m (NRHP point is parcel-scale, footprint named). Footprint u-8.3..10.0/v-6.2..4.8 reads wing-west + main-east, south faces flush as photo.
Chosen GERS da6d15dc-c8cf-4b11-be74-85c369c9765f v1, score 55.0, dist 148.2 m,
area 178.4 m2, Overture height None, name 'Aspendale',
evidence ['polygon-overlap 1.00 of footprint', "name-sim 1.00 'Aspendale'"]. NRHP point [-75.68586491301548, 39.222161109193266] (never the anchor).
Anchor = footprint ring vertex-mean (-75.6868154, 39.22093636666667), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: bays/doors/windows per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, cornices,
   chimneys/dormers/portico as documented.

Heights: eave 6.3 m, total 10.2 m. Eave 6.3/ridge 9.2m main (2 stories, photo proportions), wing eave 3.4/ridge 5.6, chimney tops 10.2.
Uncertainties: unseen elevations follow documented bay rhythm; inferred
splits and any footprint problems are stated in the match decision and
sculpt.py docstring. Status held pending independent judge.

Stage 5 (fix round, judge HELD 3.50, openings 2.5): N/S facades corrected
5-bay -> 3-bay (windows t=0.167/0.833 + center door below, 3 above, both
photos); shutters moved to true centres, dark louvered upper shutters added;
stuccoed end-wall panels; north wing lean-to with door/window (north photo);
wing chimney narrowed to tall thin stack. Render checked: regular 3-bay
rhythm, silhouette unchanged apart from lean-to. Awaiting re-judge.

## Judge reviews

# Judge — 70000170 Aspendale (Kent, DE)
Separate critical judge (KJ1 retry), did not sculpt. Evidence: README+sculpt.py, cache-K1 nomination Text/Photos (south + north elevations viewed), fresh render of candidate.gltf.
Final scores: 4.0/2.5/3.5/3.5/4.0 = 3.50
Verdict: HELD
Largest discrepancy: North/south facades modelled 5-bay (4 windows + center door below, 5 above) but both photos show identical 3-bay facades (2 windows + center door below, 3 above).
footprintProblem: none
Identity: confident — exact-name Overture footprint, polygon overlap 1.00, wing-west/main-east with south faces flush as photographed; not wrong-building.
Justification: Massing/roof 4.0 — 2-story gabled brick main (36x32 ft proportions) + lower 1.5-story west frame wing, correct ridge/eave relationship. Openings/bays 2.5 — regular rhythm but wrong bay count on both principal facades (see above); wing door/window roughly right, north wing lean-to/shed roof in photo missing. Features 3.5 — twin end chimneys coupled by curtain walls, beltcourse, cornice band, steps and lower shutters present; upper louvered shutters and door transoms not clearly modelled, wing chimney square vs tall thin stack in photo. Materials/color 3.5 — brick main / dark frame wing correct, but stuccoed end walls not differentiated from brick. Footprint fit 4.0 — named footprint, plan split plausible; wing depth inferred. Regularity/regression: windows regular (no irregular overlap), but added bays are complexity without evidence. Silhouette: chimneys/curtain walls correct in kind. HELD because openings <3 despite mean 3.50.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 4.0/4.0/4.0/4.0/4.0 = 4.0
Verdict: PASS
Largest discrepancy: Door transoms and modillioned cornice are not legibly modelled, and wall/roof palette is flat compared with the brick/stucco/shingle variation in the photos.
footprintProblem: none
Justification: Stage-5 fix verified in fresh render + sculpt.py vs south/north photos: both principal facades now regular 3-bay (2 shuttered windows + centre door below, 3 above), correcting the prior 5-bay error with no regularity regression. Paneled pale lower / dark louvered upper shutters, stuccoed end-wall panels, north wing lean-to with lattice door/window, and narrowed tall thin wing stack all match the photos. Massing/roof unchanged and correct (2-storey gabled main, lower west frame wing, twin end chimneys coupled by curtain walls, beltcourse/cornice bands, steps). Materials brick main / dark frame wing / stucco ends now differentiated. Footprint fit unchanged: exact-name footprint, wing-west/main-east, south faces flush. Identity confident. Pass bar met (mean >=3.5, none <3, footprint >=3); candidate.gltf == rounds/stage-5.gltf.
