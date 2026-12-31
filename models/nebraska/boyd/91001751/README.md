---
nrhp_ref: '91001751'
name: SS Peter & Paul Catholic School
state: nebraska
county: boyd
city: Butte
address: Jct. of 2nd and Broadway Sts., SE corner
gers_id: 8462c010-47ff-4451-8aa7-ff26ba675fab
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; low-margin/reassigned match, see README
lon: -98.85288765
lat: 42.9150148
eave_height_m: 8.6
total_height_m: 15.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001751.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001751.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001751
sculpt: sculpt.py
anchor:
  lon: -98.85288765
  lat: 42.9150148
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000000998c1997b658c02aae85b4217545404876001f97b658c09ea921bb1c754540c65b9d5294b658c0f7ac6bb41c7545407f7e294d94b658c084b1cfad2175454000998c1997b658c02aae85b421754540
  bbox:
  - -98.8529737
  - 42.9149385
  - -98.8528016
  - 42.9150911
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; low-margin/reassigned match, see README
  sculptor_agent: a4c4f479-d114-4831-94ff-11531fc3cd57
  judge_agent: 83dfc71f-0236-4fa3-b4ce-aeb8d8f1d7e1
  fix_agent: c897f948-edaa-41f5-9711-25568de17a12
  rejudge_agent: 40be9ec9-1ef6-4ac0-89da-0276ee954ed3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001751 — SS Peter & Paul Catholic School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: judge HELD (see JUDGE.md); stage-5 fix applied, awaiting re-judge.

5. Fix round: Judge HELD 4/3/4/4/2=3.4, largest discrepancy: footprint identity unverified (score 19.1, identity_held stands; no imagery verification available this round). Stage-5 geometry fixes: dormers corrected nine->eight documented (E3+W3 inferred mirror+N1+S1), steel fire escape added on west side (Section 7), side arched windows widened and basement lights added so side elevations read, total height now 15.35 m incl. belfry/cross (roof top 11.8 m).

## Evidence (Section 7 read; Photos PDF viewed)

1909 two-and-half-story Renaissance Revival brick school, raised basement, truncated hipped roof, eight shingled dormers, central belfry with cross, two brick chimneys, round-arched brick window hoods, concrete sills, central entry with shed overhang on brackets, double doors+sidelights. Photo 1 looking west: east front, triple windows each side both floors, central wide dormer flanked by small dormers.

## Match decision

Rejected top 1db7a2fe score41.3 named 'Saints Peter and Paul Catholic Church' 535m2 (church, wrong building). Chosen 8462c010 score19.1 dist20.9m area235.0 plain rectangle 14.0x16.9m, height5.63; rejected a401709d L-shaped 296m2 (rectory/garage-like). Identity by rectangular form + front-width/eave proportion, identity_held.
Chosen GERS `8462c010-47ff-4451-8aa7-ff26ba675fab` v2, score 19.1, dist 20.9 m,
area 235.0 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-98.85288765, 42.91501480), never the NRHP point
(-98.85255371699998, 42.91489497200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.0×16.9 m frame (u east, v north), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, dormers/chimneys/porch/signage as documented; lettering not modelled.

Heights eave 8.6 m / total 15.35 m from nomination form, story count and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.5, 0.27, 0.21, 1], ROOF [0.3, 0.29, 0.3, 1],
ACCENT [0.82, 0.8, 0.74, 1], texture brick, from evidence/photo tones.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, for 09000904, photos embedded in the Text PDF; Photos PDF not digitized).

## Judge reviews

# Judge — 91001751 SS Peter & Paul Catholic School (independent judge ne1-1, did not sculpt)

Scores: 4/3/4/4/2 = 3.4
Verdict: HELD
Largest discrepancy: footprint identity is unverified — the chosen plain rectangle scored only 19.1 at 20.9 m (after rejecting the named church), so the model may be rooted on the wrong building.
footprintProblem: unsure-match

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Evidence compared: nomination Section 7 (two-and-half-story Renaissance Revival brick school, raised basement, truncated hipped roof, eight shingled dormers, shingled belfry with white metal cross, two brick chimneys, round-arched hoods) and Photos PDF Photo 1 (east front looking west) from cache-ne1-1, against a fresh render of candidate.gltf. Materials scored from palette/texture (red brick, dark shingle, light trim); render wall tint is a texture-default artifact.

Critique: As a building portrait this is strong: truncated hip, central wide dormer flanked by small dormers, triple windows each side of the east front on both floors plus basement lights, central entry with shed overhang on brackets and steps, belfry with cross, and two chimneys. Deductions: nine dormers are modelled against eight documented; side-elevation arched windows are coded but do not read in the render (the visible side wall is blank), so openings cannot be verified visually; the documented steel fire escape is absent; total height to cross (15.35 m) exceeds the stated total 11.8 m, which apparently excludes belfry/cross. The decisive problem is the match: rejecting the 535 m2 named church was correct, but the chosen 14.0x16.9 m rectangle (Overture height 5.63 m vs modelled eave 8.6 m) is an inference, identity_held.

Regression/detail check: triple-window rhythm is regular; belfry cross is a cross, not a spire/statue; dormer count and blank-render side windows are the detail defects; no signage invented.
Fix direction: verify identity (imagery/address) before geometry fixes; then eight dormers, fire escape, and visible side windows.

## Re-judge (independent, did not sculpt/fix; stage-5)

Final scores: 4/3/4/4/2 = 3.4
Verdict: HELD
Largest discrepancy: footprint identity is still unverified — chosen plain rectangle scored 19.1 at 20.9 m after correctly rejecting the named church, so the strong portrait may be rooted on the wrong building.
footprintProblem: unsure-match

Regression/detail check vs stage-3: dormers corrected to eight documented, west fire escape added per Section 7, side arched windows/basement lights now read in render, total height clarified incl. belfry/cross; triple-window rhythm regular, cross is a cross not spire/statue, no signage invented. No regression; hold is identity/footprint only.
