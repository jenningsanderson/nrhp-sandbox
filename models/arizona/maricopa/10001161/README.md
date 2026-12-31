---
nrhp_ref: '10001161'
name: Halm, George M. and Howard, Mary Alverda, House
state: arizona
county: maricopa
city: Phoenix
address: 6850 North Central Ave
gers_id: 731d09be-50bf-4ef6-8998-8298fb69c206
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07443558
lat: 33.53792389
eave_height_m: 6.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001161.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001161.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001161
sculpt: sculpt.py
anchor:
  lon: -112.07443558
  lat: 33.53792389
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000004fd08140c2045cc0f71274c5d6c440404abac1abc0045cc086fb6df4d6c44040ebb188bcc0045cc0916fa58dd9c44040cd0b0b49c1045cc061bdf671d9c440406d03d259c1045cc05fab4e18dec4404072ffeca2c3045cc088580e3edec44040253493b9c3045cc0db087a5ee0c4404036261f16c5045cc0a57fee70e0c44040a17d5127c5045cc059a65f22dec44040b8ea950dc6045cc05fab4e18dec440402a30ae02c6045cc0c6f8307bd9c4404095a1855fc5045cc097321587d8c44040ef48ab10c5045cc097321587d8c4404072721afdc3045cc0d9976c3cd8c4404072721afdc3045cc0912d2691d8c4404072ffeca2c3045cc097321587d8c4404019e59997c3045cc0d2d4fc42d9c4404002052857c2045cc0085e8830d9c440404fd08140c2045cc0f71274c5d6c44040
  bbox:
  - -112.0745882
  - 33.5378043
  - -112.0742597
  - 33.5380994
publishable: false
footprint_problem: none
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10001161 — Halm, George M. and Howard, Mary Alverda, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Halm-Howard House 1907 Mission Revival, Section 7 + photo read: two-story stucco-brick, low-pitch hipped round clay tile roof, belcast eaves, belt course, east facade 107ft with garage south, carport north, recessed arcaded veranda, arched windows/fanlights, chimneys west+north hips. Terracotta stucco in photo.

## Match decision

Chosen GERS `731d09be-50bf-4ef6-8998-8298fb69c206` v1, score 26.9, dist 13.1 m,
area 609.9 m². nearest 13.1m score 26.9 assumptive identity_held; 32.6m NS extent matches 107ft facade, size convergence
Anchor = footprint ring vertex-mean (-112.07443558, 33.53792389), never the NRHP point [-112.07420197999994, 33.53811200500007].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 6.2 m / total 8.2 m. Palette wall [0.82, 0.62, 0.48, 1], roof [0.62, 0.32, 0.22, 1], texture stucco;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): recessed arcaded veranda full width of east facade (banded piers, spandrel band, arch trim over open bays, roof attached to main wall), paired upper windows, main block widened to footprint, carport beam/wood posts. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 10001161 Halm, George M. and Howard, Mary Alverda, House

Scores: 3.5/3/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: recessed arcaded veranda modelled as flat slab on posts; assumptive identity and narrower-than-footprint main block
footprintProblem: none

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
Real 2011 Section 7 + photo read: two-storey stucco-brick Mission Revival, low hipped round clay tile, belcast eaves, belt course, east facade 107ft, garage south, carport north, recessed arcaded veranda banded piers, arched windows/fanlights, paired upper windows pilasters, chimneys west/north hips, terracotta stucco. Renders; renderer ignores stucco TEXTURE so terracotta wall palette [0.82,0.62,0.48] not shown, tile roof red-brown shown.

## Critique
Massing: hip main + south garage hip + north carport correct disposition. Openings: east arches/upper singles, not paired/pilaster/fanlight detail, bowtie. Features: belt course/chimneys present; veranda slab/posts not arcaded/recessed, belcast eaves/crest absent. Materials: tile/terracotta palette good. Footprint: assumptive nearest 13.1m cap 3; modelled u -10..12 vs fp -14.2..16.3 shrink, v extent matches 107ft.

## Regression / detail check
Regression/detail: defining veranda simplified; carport/veranda accent-black posts, roof shards. Script==candidate stage-3. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: assumptive identity cap; arcaded veranda piers/arches present but belcast eaves, crest and true recessed arcade depth simplified
footprintProblem: none

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

Veranda fix verified: recessed wall with arched windows/fanlights and entry behind arcade, paired upper windows, belt course, chimneys seated in hips, garage south and carport north attached, clean panels no bowtie, accent dark glass only, bbox widened toward footprint. Terracotta stucco palette in README/sculpt.py (texture ignored) with red clay-tile roof shown. Assumptive nearest-match identity_held caps footprint at 3 and mean below pass.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
