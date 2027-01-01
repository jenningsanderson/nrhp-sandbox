---
nrhp_ref: '80000965'
name: Appling County Courthouse
state: georgia
county: appling
city: Baxley
address: Courthouse Sq.
gers_id: a257fc95-c05c-447d-b06d-39b412d374be
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.349217
lat: 31.7780795
eave_height_m: 9.0
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000965.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000965.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000965
sculpt: sculpt.py
anchor:
  lon: -82.349217
  lat: 31.7780795
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ef9fb82d5b9654c08fdbd4e539c73f40b33cb4345c9654c0b57867a329c73f40977accf6579654c0b784d78926c73f40d4ddd0ef569654c091e744cc36c73f40ef9fb82d5b9654c08fdbd4e539c73f40
  bbox:
  - -82.3493778
  - 31.7779318
  - -82.3490562
  - 31.7782272
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000965 — Appling County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged 2/2/2/3/4 = 2.60 HELD (JUDGE.md, footprintProblem: none); stage-5 fix awaiting re-judge.

## Evidence

Text-only (Photos PDF not digitized): two-story Neoclassical limestone/concrete courthouse, banded rustication, simple full entablature, two-story tetrastyle Corinthian portico, pedimented, centered between end pavilions, oculus in pediment, side center pedimented pavilions with Corinthian pilasters, octagonal domed clock tower, cross plan with four entrances. No photo viewed.

## Match decision

Chosen score 130.0 point-in-footprint, name-sim 1.00, dist 0, area 702.9m2, margin 129.2. Rectangle 25.2x28.0m.
Chosen GERS `a257fc95-c05c-447d-b06d-39b412d374be` v2, score 130.0, dist 0.0 m,
area 702.9 m², Overture height 11.126648902893066, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity confidence: confident name+point.
Anchor = footprint ring vertex-mean (-82.34921700, 31.77807950), never the NRHP point [-82.34922558099998, 31.778063062000058].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -12.0°), roof/tower/portico massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices/parapets, chimneys, porch/portico/steps, dormers/discs as documented; lettering not modelled.
5. Fix (judge largest, text-only): hip lowered/cleaned (ridge 11.1 m), full-depth end walls replaced by front/back end pavilions with pediment gables plus side-centre pavilions with entablature caps, octagonal clock stage (r3.05, 11.3-14.35 m) with trim ring and octagonal dome cone to 16.5 m, clock discs on four sides, pediment oculus enlarged, banded rustication bands added.

Heights eave/total per front matter from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference: Photos PDF not digitized, text-only; dome approximated as octagonal cone, Corinthian detail simplified.
Mapillary not used — NPS text/photos
were sufficient, or (courthouses) photos not digitized and labelled text-only.

## Judge reviews

# Judge review - 80000965 (Georgia j-ga12, independent judge, local only)

Scores: 2/2/2/3/4 = 2.60
Verdict: HELD
Largest discrepancy: octagonal domed clock tower is a tiny pyramid on a mangled oversized hip roof and end/side pedimented pavilions are absent
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7 + photos in cache-ga12 (text-only where noted), candidate.gltf render, README match decision. Sculpt.py not edited by judge.

Text-only (Photos PDF not digitized), judged against Section 7 only. Two-story limestone/concrete block, tetrastyle portico columns and central tower position are attempted, but portico pediment/oculus, banded rustication, full entablature, Corinthian detail and cross-plan four entrances do not read; windows are sparse triangular marks. Stone palette plausible. Point-in-footprint name match (130.0, 702.9 m2) is secure, rectangle fits.
Regression/detail check: Window marks regular-ish but too sparse; tower cap is a pyramid, not documented octagonal dome/clock, no signage invented. Rebuild roof/portico/pavilions cleanly.

## Re-judge — rj-ga12 (separate agent, stage-5 candidate = stage-5.gltf, hash-verified)

Final scores: 3/2/3/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Octagonal domed clock tower and pavilions now exist, but the lowered hip still swallows the portico pediment/pavilions and windows remain sparse triangular/clipped marks.
footprintProblem: none

Evidence: Re-read Section 7 in cache-ga12 (two-story limestone/concrete courthouse, octagonal domed clock tower, two-story tetrastyle Corinthian portico with pediment/oculus centred between end pavilions, side-centre pedimented pavilions with pilasters, banded rustication, full entablature, cross plan/four entrances); Photos PDF not digitized, text-only. Fresh render /tmp/rj-ga12/80000965-cand.png viewed vs stage-3; candidate.gltf md5 matches rounds/stage-5.gltf.
Critique: Massing/roof 3 — tower stage/dome, end and side pavilions and portico columns are now present, but hip planes remain oversized and pavilion gables read as roof fragments. Openings/bays 2 — windows sparse, several clipped to slits/triangles, four entrances do not read. Features 3 — clock discs on four sides, enlarged oculus, rustication bands and entablature attempted; Corinthian detail simplified as flagged. Materials/color 3 — limestone/concrete palette plausible, roof colour inferred text-only. Footprint fit 4 — point-in-footprint name match (130.0, 702.9 m2) secure, rectangle fits with portico/pavilion projections.
Regression/detail check: No irregular-window regression beyond pre-existing clipping; tower is now octagonal dome, not a plain pyramid, no signage invented. Next fix: shrink hip behind entablature, clean pavilion/portico pediments, and populate regular two-story bays on all elevations.
