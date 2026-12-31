---
nrhp_ref: '87001599'
name: Adams County Courthouse
state: idaho
county: adams
city: Council
address: Michigan St.
gers_id: null
overture_version: null
status: held
lon: -116.438504
lat: 44.727522
eave_height_m: 8.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001599.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001599.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001599
sculpt: sculpt.py
anchor:
  lon: -116.438504
  lat: 44.727522
  method: historic-site coordinate, 107 Michigan St (sculpt origin); demolished 2017,
    no extant footprint
  verified: false
  footprint_source: none - demolished November 2017
  footprint_wkb_hex: null
  bbox:
  - -116.438504
  - 44.727522
  - -116.438504
  - 44.727522
publishable: false
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; demolished Nov 2017; evidence model only, no extant footprint,
  gers_id null
footprint_problem: demolished
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 1.0
  footprint_fit: 1.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues; demolished Nov 2017; evidence model only, no extant footprint,
    gers_id null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001599 — Adams County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-4.gltf` (= candidate, re-root fix). Stage-5: `rounds/stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

2.5-story courthouse raised basement, three bays either side centered entrance, dark red brick, hipped metal roof scalloped eaves, concrete foundation, 1/1 sash, entry 4/1 flanking double doors, dormer round arch, Tuscan columns curved pediment, relieving arches lozenge insets. Photo from northwest.

## Match decision

NO EXTANT FOOTPRINT: historic courthouse at 107 Michigan St was demolished in November 2017; corrected candidates are all 309-400 m from the (erroneous, ranger-station-area) NRHP point and the top candidate db8ef6f9 is the named Latter-day Saints church - none is the courthouse, and the previously chosen fb6c192f east of US 95 does not verify by address/centroid. Evidence model kept at documented size, re-rooted to the historic site coordinate for 107 Michigan St (-116.438504, 44.727522); gers_id/overture_version null, FOOTPRINTS empty. Flagged demolished/no extant footprint. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Anchor = historic-site coordinate (-116.438504000, 44.727522000), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.69x10.83 m block on footprint axes (u at 90°, front at +v, centre offset OU=0.0 OV=0.0 in envelope), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses as documented; lettering not modelled.

Heights eave 8.0 m / total 10.4 m from nomination form and
photo proportion. Palette wall [0.48, 0.22, 0.17, 1], roof [0.45, 0.44, 0.43, 1], accent [0.85, 0.82, 0.76, 1],
texture brick. Gaps: unseen elevations follow documented rhythm; front
orientation inferred from photo caption/address, flagged where assumptive.
Mapillary not used — NPS text/photos sufficient.

## Stage-5 fix (2026-12-30, post-re-root)

Stage-5 fix: demolished-evidence model made honest and L-shaped per nomination (front wing 3 bays either side of centre entry + rear wing; no extant footprint, gers null, demolished Nov 2017 — this is an evidence reconstruction at the historic site, not a matched extant building); exploded curved-pediment drum replaced by a half-disc curved pediment masked by the entablature on Tuscan columns; plain regular 1/1 sash with relieving-arch bands, raised basement, round-arch dormer, scalloped-eave brackets. Status remains held pending independent re-judge; pre-re-root JUDGE.md scores not updated here.

## Stage 6 fix (2026-12-30)

Stage 6 fix: Quality only — demolished 2017, gers null/no extant footprint cap stands. Curved pediment rebuilt as clean half-disc cap over entablature (door/sidelights re-seated on mask face, columns clear); rear/side elevations glazed; dark sash. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-6.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Judge — 87001599 Adams County Courthouse (adams, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-1, plus idaho-matches.json match evidence. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color.

Scores: 2/2/1/3/2 = 2.0
Verdict: HELD
Largest discrepancy: Exploded curved-pediment geometry forms a huge curved wall; narrow 170 m2 twin footprint is too small/deep for the wide 3-bays-either-side courthouse and identity vs its twin is unresolved
footprintProblem: unsure-match

Photo: 2.5-story dark-red brick courthouse on raised basement, centered Tuscan-column entrance with curved pediment, dormer with round arch, hipped metal roof, 1/1 sash. Model crams arched pointy windows onto a short front, blank long side, dormer present. Fix: resolve twin-footprint identity first, fix curved feature scale, widen bay rhythm, plain 1/1 sash.

## Independent re-judge — stage-5 (2026-12-30, post-re-root)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-5.gltf at four rotations vs nomination Section 7 + Photos PDF (cache-tranche1-1), checked regression/orientation against prior pre-re-root JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass: mean>=3.5, none<3, footprint>=3.
Final scores: 3/3/2/3/1 = 2.4
Verdict: HELD
Largest discrepancy: Demolished 2017, no extant footprint (cap): evidence reconstruction only; curved pediment/entrance geometry garbled, rear blank
footprintProblem: demolished-no-footprint

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3/3/3/3.5/1 = 2.70
Verdict: HELD
Largest discrepancy: Demolished 2017 with no extant footprint (cap); curved pediment now clean but oversized fan disc and deep L massing vs wide courthouse photo
footprintProblem: demolished-no-footprint
