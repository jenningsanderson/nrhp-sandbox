---
nrhp_ref: '81000200'
name: Quitman County Jail
state: georgia
county: quitman
city: Georgetown
address: Main St.
gers_id: 665d0a2c-7ef8-44f1-8ece-26df783092a2
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; NE re-root accepted by re-judge (no leaveOffMap; stage-3 wrong-building
  superseded); residual inferred subset boundary in merged outline, one-of-several
lon: -85.10918328
lat: 31.88611044
eave_height_m: 6.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000200.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000200.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000200
sculpt: sculpt.py
anchor:
  lon: -85.10918328
  lat: 31.88611044
  method: merged-outline-ring-vertex-mean (sculpt origin, inside southern subset;
    jail modelled as southern east-front subset of merged outline)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000001adb1088fc4655c0c4a40925dde23f407fff417ffc4655c04b485ae0e1e23f400dcbfa28fe4655c0e0354305e2e23f404299a14cfe4655c007f3b281cfe23f408474c295fd4655c066fbeb70cfe23f4019349996fd4655c0ccacef0dcfe23f408563f1f6fb4655c037bf06e9cee23f405bcd3ae3fb4655c02caa3418d9e23f4091532a97fc4655c0a3224e27d9e23f409d741195fc4655c061a35126dae23f40e4f56052fc4655c0e4254921dae23f40d2b8814cfc4655c047270120dde23f401adb1088fc4655c0c4a40925dde23f40
  bbox:
  - -85.1092712
  - 31.8859697
  - -85.109124
  - 31.8862613
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; NE re-root accepted by re-judge (no leaveOffMap; stage-3
    wrong-building superseded); residual inferred subset boundary in merged outline,
    one-of-several
  sculptor_agent: 7ea453e9-37c2-4583-896e-1bcd7c5c23ed
  judge_agent: af25f5ea-612d-480f-9311-b79bd9ebb779
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000200 — Quitman County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (old NW placement, superseded), `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 re-root awaiting independent re-judge. Stage-3 judge (JUDGE.md): 2.60 HELD, footprintProblem: wrong-building, leaveOffMap on the old NW placement — superseded by the stage-5 NE re-root below; re-judge must confirm before publishing.

## Evidence

1891 Quitman County Jail, Georgetown: two-story brick (common bond) square-plan jail, no visible foundation, brick water table, east front facade with three off-centre first-floor openings (taller arched-lintel door to misdemeanor cell/stair, arched window, arched door to jailer's office), stringcourse between floors, centrally positioned second-floor four-over-four arched window flanked by inset brick panels with corbelled tops, brick frieze + wood cornice, standing-seam copper hip roof, octagonal wooden cupola with conical metal roof and weathervane, two interior chimney stacks with corbelled caps, all windows barred. Photos 1-2 viewed (east front, NW rear).

## Match decision

STAGE-5 RE-ROOT (judge identity finding, defensible): previous chosen footprint
3e1cf3fd (88.3 m², NW of the courthouse) is REJECTED — 95000718 Section 7:
"To the northeast of the courthouse is the Old Quitman County Jail", and the NW
footprint also sat ~38 m west of the courthouse east/Main St frontage line.
Re-rooted to NE candidate `665d0a2c-7ef8-44f1-8ece-26df783092a2` v4
(376.9 m², Overture/OpenStreetMap, no height; score 1.5 / dist 38.5 m in the
81000200 candidate list because the NRHP point is misplaced, 29.6 / 10.4 m
against the 95000718 point): immediately north of the courthouse footprint
049e3fe5, east face aligned with the courthouse east face. The outline is
merged/one-of-several (~13.9×32.2 m): only its southern east-front subset is
modelled as the square-plan jail (10.8×8.8 m, east face on the outline east
face), the documented small 1995 rear (west) brick office addition is a low
mass in the outline's west strip, and the northern merged neighbour in the
outline is NOT modelled. Identity confidence moderate: documented NE
direction + Main St frontage alignment + square plan converge; merged outline
and subset boundary are the residual uncertainty (footprintProblem to be
re-judged, expected one-of-several rather than wrong-building; the old
leaveOffMap applied to the superseded NW placement, not this re-root, but the
model stays held until re-judge).
Anchor = merged-outline ring vertex-mean (-85.10918328, 31.88611044), verified inside
the southern subset, never the NRHP point (-85.10961460799996, 31.885792285000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses/roof/towers as documented (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/cupola/spire/signage as documented;
   lettering not modelled.
5. Fix round (stage-5): re-rooted NW→NE merged outline subset as above; hip roof shallowed (ridge 8.7→8.3 m), cupola shrunk (r 1.15→0.8 m, cone 1.45→1.0 m), barred-window bars added east/sides, rear office addition modelled low at west. Regression check vs stage-3: same documented form/openings, smaller cupola/shallower hip per Photo 1, no new ornament.

Eave 6.6 m / total 10.4 m incl. small cupola+weathervane from two-story form + photo proportion; merged NE outline has no Overture height.
Gaps/inference: merged-outline subset boundary inferred (jail square + rear addition vs northern neighbour); copper roof colour inferred weathered from text (B/W photos); side window counts from Photo 1-2 rhythm; bars shown as verticals on east/side upper windows.

## Judge reviews

# Judge review - 81000200 (Georgia j-ga1, independent judge, local only)

Scores: 3/3/3/3/1 = 2.60
Verdict: HELD
Largest discrepancy: identity: chosen footprint is NW of the courthouse, contradicting 95000718 Section 7 'To the northeast of the courthouse is the Old Quitman County Jail'
footprintProblem: wrong-building

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7 + photos in cache-ga1 (text-only where noted), candidate.gltf render, README match decision. Sculpt.py not edited by judge.

PRIORITY IDENTITY FINDING: do not publish this placement. Chosen GERS 3e1cf3fd (88.3 m2, centre approx -85.10958, 31.88594) lies west/northwest of the courthouse footprint 049e3fe5 (lon -85.10948..-85.10912, lat 31.88566..31.88589), set back ~38 m west of the courthouse east/Main St frontage line. The 1995 nomination explicitly places the Old Jail northeast of the courthouse. The NE/N candidate 665d0a2c (376.9 m2, lon -85.10927..-85.10912, lat 31.88597..31.88626) sits immediately north of the courthouse with its east face aligned to the courthouse east face; its southern ~14 m square portion is consistent with the square-plan east-front jail, likely merged in Overture with the 1995 rear office addition and/or a northern neighbour (one-of-several/merged outline to resolve on rematch). Size alone (chosen 10.8x8.8 m) does not overcome explicit direction + frontage alignment. Sculptor correctly flagged this; judge confirms HELD.
Form, if rematched: square two-story brick mass, stringcourse, inset second-floor panels, arched openings and two chimneys are present, but hip roof is too steep/pyramidal and octagonal cupola/conical cap are oversized against Photo 1's small low cupola; barred windows are not individually shown. Copper-green roof is a weathered inference from B/W photos.
leaveOffMap: wrong-building identity - chosen NW footprint contradicts documented NE location; rematch to NE candidate before publishing.
Regression/detail check: openings regular and arched; cupola/weathervane present but overscaled, no signage invented. Fix is rematch/re-root first, then shrink cupola and shallow the hip.

## Re-judge (Georgia rj-ga1, separate independent judge, local only)

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: hip roof still reads too steep/pyramidal and the cupola too prominent against Photo 1's shallow hip with deep eave and small low cupola, though both were reduced in stage-5
footprintProblem: one-of-several

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Re-read Section 7 (including 95000718 'To the northeast of the courthouse is the Old Quitman County Jail'), viewed cache-ga1 Photos 1-2 and fresh stage-5 render vs stage-3; candidate.gltf = rounds/stage-5.gltf. Stage-5 NE re-root is accepted: east face aligned with courthouse/Main St frontage and square-plan subset modelled within the merged 665d0a2c outline, northern neighbour not modelled, low rear office addition at west. The stage-3 wrong-building/leaveOffMap applied to the superseded NW placement and does not apply to this re-root; no leaveOffMap for stage-5. Residual uncertainty is the inferred subset boundary in the merged outline, hence footprint fit 3 / one-of-several. Square two-story brick mass, stringcourse, inset panels, arched barred openings and two chimneys present; copper-green roof is a weathered inference from text/B/W photos.
Regression/detail check: openings regular/arched with bars added; cupola/weathervane present and smaller, no signage invented; no regression vs stage-3 form. Sculpt.py not edited.
