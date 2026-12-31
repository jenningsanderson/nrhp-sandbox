---
nrhp_ref: '100008600'
name: St. Mary's Episcopal Church
state: rhode-island
county: Newport
city: Portsmouth
address: 324 East Main Rd.
gers_id: 544a14f4-24bd-47bb-ad8e-de93336ff157
overture_version: 4
status: held
lon: -71.2611156
lat: 41.5472088
eave_height_m: 5.2
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008600.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008600.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008600
  nomination_ri: https://preservation.ri.gov/media/7931/download?language=en
  note: NPS pdfhost placeholder; RIHPHC nomination text read via browser (Cloudflare
    blocks direct fetch)
sculpt: sculpt.py
anchor:
  lon: -71.2611156
  lat: 41.5472088
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000025b8ec6bb8d051c0a6cbacef0dc644404818062cb9d051c048cfe3e60ac6444080e4e7d0b3d051c0208ab8ef07c644405d84ce10b3d051c07d8681f80ac6444025b8ec6bb8d051c0a6cbacef0dc64440
  bbox:
  - -71.261302
  - 41.5471172
  - -71.2609293
  - 41.5473003
publishable: false
held_reason: provisional reassignment at published coordinates, zero candidates at
  parcel point; identity provisional
footprint_problem: none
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
  held_reason: provisional reassignment at published coordinates, zero candidates
    at parcel point; identity provisional
  sculptor_agent: 00071ee5-dfa5-41e7-835f-c47b7339687d
  judge_agent: 2f041b42-80c2-4648-b493-cacfbde77c4f
  fix_agent: 7d766dc9-3053-4688-92e0-c7bb7c0075ce
  rejudge_agent: 2406fe32-fb44-47f3-b3ce-097efca38933
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008600 — St. Mary's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate). Stage-3 = candidate, verified
by standalone rerun (hash equality) 2026-12-31. Rendered facade-facing
(`render.png`) and compared with nomination photos/text. **Sculptor only —
awaiting independent judge; no score/verdict claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

1847-49 Richard Upjohn Gothic Revival fieldstone church (Portsmouth, not Newport 08000153); nave 'about 76 feet long and about 33 feet wide', chancel 'about 20 feet square' east, south entry ell 14x11ft second bay from west, west buttressed projection 15x5ft rising to bell cote, steep slate front-gable roofs, brownstone trim/crosses, angled corner buttresses, four pointed-arch stained windows each nave side, large east chancel window, sacristy north of chancel, two stone chimneys north.

## Match decision

ZERO candidates at NRHP parcel point. Rematch at published 41.5472,-71.2611/place 41.546843,-71.26155: reassigned provisional to 544a14f4 v4 area321m2, 29.0x10.9m rectangle matching nave+chancel 96x33ft; larger 94ec12d8 863m2 merged complex rejected.
Chosen GERS 544a14f4-24bd-47bb-ad8e-de93336ff157 (Overture version 4, 2026-12-16.0).
Anchor = footprint ring vertex-mean (-71.26111565, 41.54720875), never the NRHP point.

## Model / stages / heights

1. Massing from Overture footprint plan/orientation and documented form
   (documented size inset/centred where footprint is merged/oversize).
2. Openings/features from Section 7 + photos (see evidence); opening planes
   proud of panelized walls, subdivided glazing.
3. Materials/refinement: explicit documented `baseColorFactor` on every
   material (wall/roof/accent/trim) in `sculpt.py`; eave 5.2 m,
   total 12.6 m from documented stories/form.
Gaps/inference: unseen elevations follow documented rhythm; fine ornament
is bands/blocks; lettering is a plain band/tablet, not modelled text.
Held, publishable false, awaiting independent judge.

## Stage 5 (judge fix round, 2026-12-31)

West projection rebuilt as buttressed bell-cote: stepped corner buttresses, single bell opening with bell, base door, cross finial; stacked tower windows removed. Stepped nave buttresses delineate bays both sides; north window rhythm offset independent of south entry ell; brownstone trim/crosses; sacristy and entry-ell side windows added. Ell/sacristy protrusions follow documented 14x11ft south entry ell and north sacristy, inset in footprint rectangle (protrude beyond chosen footprint as documented).
Candidate = `rounds/stage-5.gltf`, verified standalone rerun hash equality; rendered and compared with nomination photos/text. Held pending independent re-judge; no score claimed.

## Stage 7 (stage-5 re-judge fix round, 2026-12-31)

Nave buttresses rebuilt real: deep plinth, vertical outer face, long sloped brownstone weathering to eave, side cheeks; diagonal angled corner buttresses added; bell-cote gable now faces west (ridge E-W) with trim opening surround and bell in dark opening; glazing muted to dark slate-blue coherent with slate roof, not flat saturated blue.
GERS/footprint/anchor unchanged. Candidate = `rounds/stage-7.gltf`, verified
standalone rerun (`python3 sculpt.py`, no args) byte-identical, sha256
`d5326fccaf0c4f2701a5e3797f45933f29902c38d77cf61921a3eaee7c2fd927`. Facade/4-azimuth render in `render.png`, compared with nomination
photos/text and stage-5 judge renders. Held pending independent re-judge;
no score claimed.

## Judge reviews

# Judge review — 100008600 St. Mary's Episcopal Church, Portsmouth (Newport tranche N2, independent judge)

Final scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: West bell-cote projection reads as stacked-window tower; nave buttresses largely missing
footprintProblem: none

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.

Method: candidate.gltf sha256 verified equal to rounds/stage-3.gltf. Read README match/evidence and nomination Section 7/photos in cache-newport-2 (RIHPHC substitutions where NPS pdfhost was placeholder). Own z-buffer renders at azimuths 0/90/180/270 in cache-newport-2/judge-renders/100008600-judge.png, compared with photos; 66000014/66000015 rendered first by judge (sculptor renders had timed out). Regression/detail check: window regularity, silhouette vs text/photos, invented features.

## Identity / match
PROVISIONAL ACCEPTED: zero candidates at parcel point, but published coordinates land on chosen 321 m2 rectangle 29.0x10.9 m, matching documented nave+chancel ~96x33 ft (29.3x10.1 m); larger 863 m2 merged complex was rightly rejected. East chancel, south entry ell and west projection positions converge with text; neighbour risk low. Anchor unverified only because reassignment is provisional.

## Justification
Fieldstone colour, steep slate gables, four pointed nave windows, south entry ell, east chancel window and north chimneys/sacristy are present. North window rhythm copies the south entry gap, corner buttresses are square blocks with no nave buttresses/angled corners, west projection has three stacked invented openings and a gable cap instead of a bell cote, and ells protrude beyond the simplified rectangular footprint. Glazing flat blue, brownstone trim only as bands.

## Stage-5 fix list
- Rebuild west projection as buttressed bell cote with single bell opening; remove stacked windows.
- Add angled/sloped buttresses delineating nave bays; correct north-side window rhythm independent of south entry.
- Brownstone architraves/crosses; verify ell protrusions against footprint/photo and note in README.

## Stage-5 re-judge — 100008600 St. Mary's Episcopal Church, Portsmouth (Newport tranche N2, independent re-judge, 2026-12-31)

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Nave buttresses are token stepped blocks, not angled/sloped buttresses delineating bays; bell-cote still tower-like
footprintProblem: none

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.
Method: candidate.gltf sha256 98e476c19622264d... verified equal to rounds/stage-5.gltf; stage-1/2/3/5 present, README stage-5 notes present. Read JUDGE history/fix list, README evidence/match, nomination Section 7/photos in cache-newport-2. Own z-buffer renders az0/90/180/270, stage 3 (top) vs stage 5 (bottom), in cache-newport-2/judge-renders/100008600-stage5-rejudge.png; regression/detail check vs stage 3 (window regularity, silhouette, invented features). Re-judge only; no sculpt/README edits.

Fix completeness: stacked west tower windows removed, single bell opening with bell/cross finial/base door present at az270, north window rhythm now offset from south entry, brownstone trim/crosses and sacristy/entry-ell windows added. Incomplete: buttresses are small square stepped stubs with little slope/angle, west projection still reads as a short tower with a pointed window below the bell opening, glazing remains flat saturated blue. Regression vs stage 3: none; pointed-window rhythm regular on both sides. Ell/sacristy protrusions follow documented sizes beyond the simplified rectangle (noted in README); identity/provisional match unchanged, FP 3. Next: sloped angled buttresses, recess bell opening into a true cote gable, mute glazing.

## Independent re-judge — stage-7 — 100008600 St. Mary's Episcopal Church (Newport tranche N2, independent re-judge, 2026-12-31)

Re-judge scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Buttresses still thin brownstone wedges rather than full stone mass; west projection tower-like
footprintProblem: none

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.
Method: candidate.gltf sha256 d5326fccaf0c4f27... verified equal to rounds/stage-7.gltf and to README stage-7 sha256; stage-1/2/3/5/7 present, README stage-7 notes present. Read JUDGE history/stage-5 fix list, README evidence/match, nomination Section 7/photos in cache-newport-2. Own z-buffer renders az0/90/180/270, stage 5 (top) vs stage 7 (bottom), in cache-newport-2/judge-renders/100008600-stage7-rejudge.png; regression/detail check vs stage 5 (window regularity, silhouette, invented features). Re-judge only; no sculpt/README edits.

Nave buttresses rebuilt with plinth, vertical face, long sloped weathering and cheeks delineating bays both sides (cf. Photo #4 sloped buttresses), diagonal corner buttresses added, bell-cote gable faces west with trim surround and bell in dark opening (cf. Photo #8), glazing muted dark slate-blue coherent with slate roof, no saturated blue. Regression vs stage 5: none; pointed-window rhythm regular, sacristy/entry ell retained.
