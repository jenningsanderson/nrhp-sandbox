---
nrhp_ref: '80004053'
name: City Hall
state: wyoming
county: Sweetwater
city: Rock Springs
address: 4th and B Sts.
gers_id: 77ca743c-b757-48e3-b95e-6edad66554f9
status: held
lon: -109.22060702000002
lat: 41.58533976
eave_height_m: 10.5
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004053.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004053.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004053
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; merged outline; tower/garage placement discrepancy
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -109.22060702000002
  lat: 41.58533976
  method: footprint-ring-vertex-mean (primary footprint)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000683403a61d4e5bc0f0b1aa14f1ca4440a1681ec0224e5bc02e6c729debca4440f03fe88f1f4e5bc00e0a945ee5ca444064247b841a4e5bc0edc49bebeaca4440683403a61d4e5bc0f0b1aa14f1ca4440
  bbox:
  - -109.220871
  - 41.5851248
  - -109.2203685
  - 41.5854822
publishable: false
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; merged outline; tower/garage placement discrepancy
---

# 80004053 - City Hall

Bespoke sculpt.py, no arguments, final = stage 5 (clean standalone).
rounds/stage-1/2/3/5.gltf, candidate = stage 5 (hash-identical), render.png
photo viewpoint. No generator/textures. Index/county README/JUDGE not touched.

## Judge / stage 5

Stage 3 HELD mean 2.60 (Massing 3.0 / Openings 2.5 / Features 2.5 / Materials 3.0 / Footprint 2.0). Stage 5 fix,
PENDING-REJUDGE: Rebuilt inside documented 90ft10x71ft10 (27.7x21.9 m) envelope centred in merged outline; main block / right gable wing / flat parapeted garage section as distinct masses. Main facade explicit: 7 regular bays (flat first, arched second), centre recessed arched entry + steps + inscription plaque, 2 fire garage doors + plaque, bullseyes rear/wing gables. Corner tower (square shaft, octagon louvred belfry, round openings, steep spire) separated from smaller round turret; bell-cast mansard cupola stepped/louvred; steep gabled dormers on front/rear/west facades. Red-stone foundation raised to 1.55 m with cap, beltcourse + corbelled cornice/brackets. FOOTPRINTS/anchor unchanged; render from Kane NE main-facade viewpoint.

Regression/detail check: 7-bay rhythm regular, dormers aligned/seated at eave, chimneys seated in slopes, tower/turret/cupola distinct with no floating geometry; inscription plaques only (no invented lettering).

## Evidence

1894 City Hall/Fire Station irregular 2-story 90'10x71'10, 7 bays, red-stone foundation, rough grey sandstone, beltcourse, corbel cornice, truncated hip, steep gabled dormers, right gable/flat garage parapet, 2 chimneys, bell-cast cupola, flat first/arch second windows, bullseyes, recessed arch door/stairs. Photos viewed: corner tower louvered belfry/round openings/steep spire, fire garage doors, round turret.

## Match decision / footprintProblem

77ca743c v1 point-in 845m2 31.8x26.6 oversize vs 27.7x21.9 documented (merged attached/garage) at 4th/B; named current Rock Springs City Hall 88m east rejected. footprintProblem: oversize/merged, proportions ~15% large; anchor unverified.
Chosen GERS: 77ca743c-b757-48e3-b95e-6edad66554f9 v1.

## Stages

1 massing in footprint; 2 openings/features; 3 materials/refinement
(judged HELD, see above); 5 fix round addressing judge largest discrepancy
+ fixes (=candidate, pending re-judge).

## Palette / heights

Wall [0.62, 0.55, 0.47, 1] roof [0.32, 0.31, 0.30, 1] accent [0.45, 0.28, 0.22, 1] texture stone;
eave 10.5m total 24.0m (documented where stated, else photo estimate).

## Gaps / unmodelled

Irregular plan still approximated within documented envelope (exact plan unknown); inscriptions as plaques, no lettering; tower height photo-estimated; anchor unverified, footprintProblem too-big/merged remains (845 m2 outline vs documented envelope).

## Judge reviews

# 80004053 — City Hall (Rock Springs City Hall / Fire Station) — Stage 3 Judge Review

Independent judge: this review was written by a separate critical judge who did not sculpt this model, scoring stage 3 unchanged against the cached nomination Section 7 text and photos (or labelled substitute evidence where noted). `candidate.gltf` was verified byte-identical to `rounds/stage-3.gltf` (md5 match) before scoring. Ship-everything / honest-quality rules apply: a HELD verdict records quality, it does not withhold the model.

## Evidence summary

Cached Text PDF Section 7 + 1979 Kane photos. 1894 City Hall/Fire Station: attached irregular two-story structure, 90 ft 10 in x 71 ft 10 in overall, seven bays across the main facade, red-stone foundation, rough grey sandstone walls, beltcourse, corbelled cornice, truncated hipped main roof, steep gabled wall dormers on each facade, right gable wing with flat parapeted section over the garages, two chimneys, bell-cast mansard cupola, flat-headed first-floor and arched second-floor windows, bullseyes, recessed arched door with stairs, 'City Hall'/'Fire Station' inscriptions, fire garage doors, and the corner tower with louvred belfry, round openings and steep spire plus a round turret in the photos. Matched outline is point-in at 4th/B but 845 m2 / 31.8x26.6 m against roughly 27.7x21.9 m documented — it merges attached/garage mass; the named current City Hall 88 m east was correctly rejected.

Identity flag: merged

footprintProblem: too-big

## Scores

| Category | Score |
|---|---|
| Massing | 3.0 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.60 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 2.60 is below the 3.5 pass bar; categories below 3 and/or footprint fit below 3 are noted in the table above (pass bar requires mean >= 3.5, no category < 3, footprint >= 3).

## Largest discrepancy

Footprint scale/merge: the model is built about 15% oversize in each dimension on a merged outline, so the irregular attached plan reads as one big rectangular stone block and the seven-bay main facade, garage wing and tower relationship cannot be verified against the documented dimensions.

## Other discrepancies

- The judged render faces a side elevation: the seven-bay main facade, fire garage doors, recessed arched entry and inscriptions — the building's identity — are not legible, and dormers coded in sculpt.py do not read on the huge grey hip roof.
- Corner tower and round turret merge into one pale cylindrical shaft with a plain cone; the photos show a distinct square-ish tower stage, louvred belfry with round openings, ornate spire cap, and a separate smaller round turret.
- Cupola renders as a low plain octagonal cap, not a bell-cast mansard cupola; beltcourse/corbelled cornice and bullseye windows are absent or illegible.
- Red-stone foundation is reduced to a thin dark plinth stripe; rough sandstone coursing is flat grey.

## Fixes

1. Rebuild within the documented 90'10" x 71'10" envelope inside the merged outline, expressing the irregular plan, right gable wing and flat parapeted garage section as distinct masses.
2. Model the main facade explicitly: seven bays, fire garage doors, recessed arched entry/stairs, inscriptions, flat first-floor and arched second-floor windows with bullseyes.
3. Separate corner tower (louvred belfry, round openings, steep ornate spire) from the round turret; rebuild the cupola as bell-cast mansard and make steep gabled dormers read on every facade.
4. Raise the red-stone foundation to its documented presence and add beltcourse/cornice banding; re-render from the Kane northeast-facade viewpoint for re-judging.

## Re-judge (stage 5)

Independent critical re-judge by a separate judge who did not sculpt or fix this model. Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (md5 `be19f999c1d5a57f77894bcf05e64a70`) and scored it against the cached nomination Section 7 text and 1979 Kane photos, README, sculpt.py and render.png.

Identity flag: merged

footprintProblem: too-big

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 2.90 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 2.90 < 3.5 and footprint fit 2.5 < 3 (pass requires mean >= 3.5, no category < 3, footprint >= 3). The merged/oversize footprint must not pass on component appearance while footprint fit remains below 3.

## Largest remaining discrepancy

The merged outline still governs the model: 845 m2 / 31.8x26.6 m against the documented 90 ft 10 in x 71 ft 10 in (27.7x21.9 m) irregular plan. Stage 5 centres a 27x21 m envelope inside it, but the plan remains essentially rectangular, the anchor is unverified, and in sculpt.py the corner tower (u 9.7-13.5) is co-located over the flat-roofed garage section and its two fire doors, whereas the Kane northeast-facade photos place the fire-station garages and the louvred corner tower at opposite ends of the composition, with the round turret and recessed entry between them. That tower/garage relationship, plus the large blank gable-wing side wall in the render, keeps the irregular attached plan from reading as documented.

Improved vs stage 3 (2.60 HELD): yes; no overall regression, but the footprint/plan problem is only mitigated. Per-fix assessment: (1) Rebuilt inside the documented envelope with main block, right gable wing and flat parapeted garage as distinct masses: partially fixed — size corrected, irregular plan and tower/garage relationship not. (2) Main facade now explicit and rendered from the Kane viewpoint — regular bays, flat first-floor and arched second-floor windows, recessed arched entry with steps, two garage doors, inscription plaques (no invented lettering), bullseyes coded rear/wing: largely fixed. (3) Corner tower separated from the smaller round turret, octagonal louvred belfry with round openings and steep spire, stepped bell-cast cupola, steep gabled dormers on front/rear/west: partially fixed — elements are distinct and seated, but belfry/cupola openings read as black slabs, dormers sit in the roof rather than as wall dormers rising from the facade, and the cupola reads pagoda-like. (4) Red-stone foundation raised with cap, beltcourse and corbelled cornice/brackets added: largely fixed, foundation still a uniform band and sandstone still flat taupe with no rough coursing.

Regression/detail check: seven-bay rhythm is regular, dormers/chimneys/tower/turret/cupola are seated with no floating geometry, and no unevidenced lettering or ornament was invented. Detail debt: tower spire/finial and belfry round openings are crude, turret windows are brown slabs, brackets/cornice are barely legible, and roof renders near-black against the photos' lighter roof planes.

Next fixes: resolve the merged footprint/anchor and express the true irregular plan; relocate/verify the corner tower relative to the garage wing against the Kane photos; make dormers true steep wall dormers; rebuild belfry/cupola louvres and round openings as openings, not slabs; add rough sandstone coursing and lighten the roof.
