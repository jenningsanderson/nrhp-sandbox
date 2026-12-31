---
nrhp_ref: '66000015'
name: Redwood Library
state: rhode-island
county: Newport
city: Newport
address: 50 Bellevue Ave.
gers_id: 2d5342e7-560e-41e8-b447-ce4861dcb521
overture_version: 1
status: finished
lon: -71.3083392
lat: 41.4864959
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000015.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000015.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000015
sculpt: sculpt.py
anchor:
  lon: -71.3083392
  lat: 41.4864959
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000230000005e4e6441bcd351c0d8b0f03f43be44402fe1d05bbcd351c048ae51c543be44403b8f8affbbd351c0c5596cee43be4440d0961870bbd351c0f140ae1e41be44402a7288b8b9d351c0fc5ef9e241be44408fc4cbd3b9d351c0ead9626d42be444066bbe765b9d351c03701e19e42be4440e3c5c210b9d351c04a16e6f340be4440f04ba203b7d351c014a1c7de41be4440137ea99fb7d351c0189a46ee44be4440d8ef2ebcb7d351c0cba0dae044be444007a2ddd7b7d351c0775ac86d45be4440c1406bd9b5d351c09be8f35146be4440ae2e02beb6d351c01b2b31cf4abe44403035f8b1b8d351c0e05a37ef49be4440a7ad11c1b8d351c033b5b63a4abe4440122d1e83bad351c040d9397249be4440fabc3d63bad351c034e900d248be444000917efbbad351c01c4b0e8e48be44407149c44abbd351c045c4831c4abe44405846d911bdd351c0fee9ab5049be444046add5c3bcd351c0112dc3c947be4440045f8720bdd351c09481a8a047be4440526ffc3fbdd351c00bb20a4048be4440e6b2d139bfd351c011a38c5d47be44406f3ab82abfd351c0be480d1247be4440af7f3221c1d351c0eeb83c3146be444080b67af3c0d351c0a1ab634b45be4440083bc5aac1d351c0a7542ef944be4440443f0922c1d351c055ec794842be4440f15a536ac0d351c0ba83d89942be4440096f0f42c0d351c032e884d041be4440c829954bbed351c06db87eb042be4440f291393bbed351c07361495e42be44405e4e6441bcd351c0d8b0f03f43be4440
  bbox:
  - -71.3086955
  - 41.4863572
  - -71.3079742
  - 41.486658
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 00071ee5-dfa5-41e7-835f-c47b7339687d
  judge_agent: 2f041b42-80c2-4648-b493-cacfbde77c4f
  fix_agent: 7d766dc9-3053-4688-92e0-c7bb7c0075ce
  rejudge_agent: 2406fe32-fb44-47f3-b3ce-097efca38933
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 66000015 — Redwood Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate). Stage-3 = candidate, verified
by standalone rerun (hash equality) 2026-12-31. Rendered facade-facing
(`render.png`) and compared with nomination photos/text. **Sculptor only —
awaiting independent judge; no score/verdict claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

1747-50 Peter Harrison one-story frame temple, central room '26 feet wide by 36 feet long', west front pedimented four-column Doric portico, entablature around building, two office wings forming half-pediments, east front plain Doric pediment three Venetian windows in arches, exterior wood cut to resemble rusticated stone, shell/dolphin doorframe; later additions east within merged library footprint, octagonal garden pavilion separate.

## Match decision

Chosen 2d5342e7 v1 score82.8 dist4.3m named 'Redwood Library and Athenaeum' area1182.3m2: library+additions merged/too-big; documented 1748 temple inset at west end, later east addition as lower secondary mass.
Chosen GERS 2d5342e7-560e-41e8-b447-ce4861dcb521 (Overture version 1, 2026-12-16.0).
Anchor = footprint ring vertex-mean (-71.30833916, 41.48649591), never the NRHP point.

## Model / stages / heights

1. Massing from Overture footprint plan/orientation and documented form
   (documented size inset/centred where footprint is merged/oversize).
2. Openings/features from Section 7 + photos (see evidence); opening planes
   proud of panelized walls, subdivided glazing.
3. Materials/refinement: explicit documented `baseColorFactor` on every
   material (wall/roof/accent/trim) in `sculpt.py`; eave 6.4 m,
   total 9.6 m from documented stories/form.
Gaps/inference: unseen elevations follow documented rhythm; fine ornament
is bands/blocks; lettering is a plain band/tablet, not modelled text.
Held, publishable false, awaiting independent judge.

## Stage 5 (judge fix round, 2026-12-31)

Temple enlarged/dominant (taller, continuous entablature, rustication bands, ashlar texture, white not beige); east addition shrunk to subordinate lower/narrower inset mass with arched windows and labelled secondary (temple east Venetian windows documented as lost to additions, not modelled on the buried east front); half-pediment office wings with west half-pediment triangles; proper triangular portico pediment replacing pyramid; shell/dolphin doorframe band with shell disc and pilasters.
Candidate = `rounds/stage-5.gltf`, verified standalone rerun hash equality; rendered and compared with nomination photos/text. Held pending independent re-judge; no score claimed.

## Stage 7 (stage-5 re-judge fix round, 2026-12-31)

East addition subordinated further to documented 1875/1913 secondary mass (11x10 m, eave 3.9/ridge 5.25 vs temple 6.8, inset; east-end openings proud boxes); half-pediment wings read (triangle to entablature, raking cornice, corner pilaster, entablature band); temple roof lowered behind pediment (ridge 8.3 vs pediment apex 9.55); glazing muted dark.
GERS/footprint/anchor unchanged. Candidate = `rounds/stage-7.gltf`, verified
standalone rerun (`python3 sculpt.py`, no args) byte-identical, sha256
`5e0c82e953c9baeeb6f9ccb2aca8075b3a78ba26c71338c0381f2a2d5e457783`. Facade/4-azimuth render in `render.png`, compared with nomination
photos/text and stage-5 judge renders. Held pending independent re-judge;
no score claimed.

## Judge reviews

# Judge review — 66000015 Redwood Library (Newport tranche N2, independent judge)

Final scores: 2.5/3/3/2.5/2.5 = 2.70
Verdict: HELD
Largest discrepancy: 1748 temple is dwarfed by oversized generic east addition; half-pediment office wings missing
footprintProblem: too-big

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.

Method: candidate.gltf sha256 verified equal to rounds/stage-3.gltf. Read README match/evidence and nomination Section 7/photos in cache-newport-2 (RIHPHC substitutions where NPS pdfhost was placeholder). Own z-buffer renders at azimuths 0/90/180/270 in cache-newport-2/judge-renders/66000015-judge.png, compared with photos; 66000014/66000015 rendered first by judge (sculptor renders had timed out). Regression/detail check: window regularity, silhouette vs text/photos, invented features.

## Identity / match
Identity confident by name (Redwood Library and Athenaeum) but footprint is merged library+additions at 1182 m2; temple inset at west end is directionally right, yet addition mass is not documented-size inset.

## Justification
Four-column Doric portico, pediment, steps and temple block are recognisable from west photo. Office wings are shed-roof boxes, not half-pediments; entablature/rusticated-stone wood siding absent (flat beige); east Venetian windows are placed on far end of a 27x16 m two-storey addition rather than temple east front, and that addition (generic hip roof, regular sash) dominates the composition unlike rear-addition photo. Portico pediment is a pyramid cap.

## Stage-5 fix list
- Shrink/reform east addition to photo/footprint evidence so temple remains primary; label addition secondary.
- Half-pediment office wings, continuous entablature, rustication bands, proper triangular portico pediment.
- Venetian windows in arches on temple east front (or document their loss to additions); shell/dolphin doorframe band.

## Stage-5 re-judge — 66000015 Redwood Library (Newport tranche N2, independent re-judge, 2026-12-31)

Final scores: 3/3.5/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: East addition still a long generic arched-window block competing with temple; half-pediment office wings barely read
footprintProblem: too-big

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.
Method: candidate.gltf sha256 7addbd18df7e1abe... verified equal to rounds/stage-5.gltf; stage-1/2/3/5 present, README stage-5 notes present. Read JUDGE history/fix list, README evidence/match, nomination Section 7/photos in cache-newport-2. Own z-buffer renders az0/90/180/270, stage 3 (top) vs stage 5 (bottom), in cache-newport-2/judge-renders/66000015-stage5-rejudge.png; regression/detail check vs stage 3 (window regularity, silhouette, invented features). Re-judge only; no sculpt/README edits.

Fix completeness: temple enlarged/dominant and white (not beige) with continuous entablature, rustication bands and proper triangular portico pediment replacing pyramid cap; east addition shrunk lower/narrower than stage 3 (extent 45.3m to 33.2m) with arched windows, shell/dolphin doorframe band present, temple-east Venetian windows documented as lost to additions in README. Incomplete: addition remains a long hip-roof block that dominates az90/180 views, office wings read as shed-roof side boxes with arched windows rather than half-pediments beginning at the entablature, temple roof behind pediment reads steep hip/pyramid. Regression vs stage 3: none in portico/openings; materials improved. Footprint still merged/too-big with additions, FP 2.5. Next: shorten/subordinate addition further to footprint/photo evidence, model half-pediment wing slopes, correct temple gable roof.

## Independent re-judge — stage-7 — 66000015 Redwood Library (Newport tranche N2, independent re-judge, 2026-12-31)

Re-judge scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: East addition still generic arched-window block and temple roof hip planes show behind pediment
footprintProblem: too-big

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.
Method: candidate.gltf sha256 5e0c82e953c9baee... verified equal to rounds/stage-7.gltf and to README stage-7 sha256; stage-1/2/3/5/7 present, README stage-7 notes present. Read JUDGE history/stage-5 fix list, README evidence/match, nomination Section 7/photos in cache-newport-2. Own z-buffer renders az0/90/180/270, stage 5 (top) vs stage 7 (bottom), in cache-newport-2/judge-renders/66000015-stage7-rejudge.png; regression/detail check vs stage 5 (window regularity, silhouette, invented features). Re-judge only; no sculpt/README edits.

East addition subordinated further (extent 33.2m stage 5 to 30.0m, lower/narrower, inset, proud east openings; temple dominant az0/180/270), half-pediment office wings read with triangle to entablature/raking cornice/pilaster (cf. west-facade photo), temple roof lowered behind pediment, glazing muted dark, rustication/entablature/portico retained. Regression vs stage 5: none in portico/openings. Merged footprint with additions, FP 3 with footprintProblem too-big allowed.
