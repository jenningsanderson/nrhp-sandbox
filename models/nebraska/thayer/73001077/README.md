---
nrhp_ref: '73001077'
name: Dill, Richard E., House
state: nebraska
county: thayer
city: Alexandria
address: Off SR 76
gers_id: 9295b768-23bf-4d48-9fd0-d5725d938b4e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; merged L footprint, house modeled in NW block
lon: -97.388584
lat: 40.24800475
eave_height_m: 3.0
total_height_m: 3.18
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001077
sculpt: sculpt.py
anchor:
  lon: -97.388584
  lat: 40.24800475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000012143fc6dc5858c080608e1ebf1f444011e0f42ede5858c0e068c70dbf1f44409a95ed43de5858c07ff8f9efc11f4440a5db12b9e05858c06d8d08c6c11f44403468e89fe05858c08751103cbe1f44405e6397a8de5858c0f8c43a55be1f4440d6ad9e93de5858c0d656ec2fbb1f4440a1a014addc5858c017467a51bb1f444012143fc6dc5858c080608e1ebf1f4440
  bbox:
  - -97.388716
  - 40.2479
  - -97.388469
  - 40.248106
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; merged L footprint, house modeled in NW block
  sculptor_agent: a4c4f479-d114-4831-94ff-11531fc3cd57
  judge_agent: 83dfc71f-0236-4fa3-b4ce-aeb8d8f1d7e1
  fix_agent: c897f948-edaa-41f5-9711-25568de17a12
  rejudge_agent: 40be9ec9-1ef6-4ac0-89da-0276ee954ed3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001077 — Dill, Richard E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: judge HELD (see JUDGE.md); stage-5 fix applied, awaiting re-judge.

5. Fix round: Judge HELD 3/3/2/3/2=2.6, largest discrepancy: merged L footprint too-big (cannot fix in sculpt; SE wing still excluded). Stage-5 geometry fix per judge direction: south elevation now near-continuous glass between concrete piers (two wide bays, sidelight, glazed door, wide east bay), roof slab thinned to 0.18 m with channel-plank seams, central fireplace given a plain masonry stack+cap.

## Evidence (Section 7 read; Photos PDF viewed)

1936 one-story prestressed-concrete channel-plank house, rectangular 38x32 ft interior, entire south facade glass for solar heat, central fireplace, flat/low plank roof. Photo 1 south facade viewed: glass panel groups, door right of centre, plain concrete piers.

## Match decision

Chosen 9295b768 score90.0 point-in-footprint dist0 area276.2 bbox21.0x22.8m: footprint is merged L (NW block ~13x12m + SE wing); house modelled in NW block at nomination 38x32ft, SE wing not modelled. footprintProblem expected too-big/merged.
Chosen GERS `9295b768-23bf-4d48-9fd0-d5725d938b4e` v4, score 90.0, dist 0.0 m,
area 276.2 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-97.38858400, 40.24800475), never the NRHP point
(-97.38866324199995, 40.24804965100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.6×9.8 m frame (u east, v north), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, dormers/chimneys/porch/signage as documented; lettering not modelled.

Heights eave 3.0 m / total 3.18 m from nomination form, story count and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.78, 0.76, 0.72, 1], ROOF [0.55, 0.54, 0.52, 1],
ACCENT [0.18, 0.22, 0.26, 1], texture stucco, from evidence/photo tones.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, for 09000904, photos embedded in the Text PDF; Photos PDF not digitized).

## Judge reviews

# Judge — 73001077 Dill, Richard E., House (independent judge ne1-1, did not sculpt)

Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: the Overture footprint is a merged L (276.2 m2) far larger than the 38x32 ft house, and the model sits offset in its NW block with the SE wing excluded, so footprint fit fails.
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Evidence compared: nomination Section 7 (one-story rectangular 38x32 ft prestressed-concrete channel-plank house, entire south wall of glass, central fireplace) and Photos PDF south-facade photo from cache-ne1-1, against a fresh render of candidate.gltf. Materials scored from palette/texture (pale concrete/stucco, grey roof); render wall tint is a texture-default artifact.

Critique: One-story flat-roof massing, south glass panel groups between concrete piers, offset glazed door, and south slab are recognisable against the photo. However the roof slab renders thick and slightly pyramidal rather than thin channel planks, the south glass does not read as an entire glass wall (panels are separated by wide solid wall), and the central fireplace chimney is a small funnel-like cap rather than a masonry chimney. North/east/west windows are generic rhythm, not evidenced. Identity itself is confident (point-in-footprint, score 90), but the footprint is merged/oversize and the modelled rectangle is placed by inference within it.

Regression/detail check: openings are regular, no overlapping complexity; no dormers/signage (correctly absent); chimney silhouette is the weak detail; piers are a correct documented feature.
Fix direction: make the south elevation near-continuous glass between piers, thin the roof slab, give the fireplace a proper chimney; footprint remains too-big until a split footprint exists.

## Re-judge (independent, did not sculpt/fix; stage-5)

Final scores: 3/4/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Overture footprint is still a merged L (276.2 m2) far larger than the 38x32 ft house, with the SE wing excluded and the house placed by inference in the NW block.
footprintProblem: too-big

Regression/detail check vs stage-3: south wall is now near-continuous glass between piers, roof slab thinned with channel seams, and fireplace stack/cap improved, matching Photo 1 better with regular openings and no invented dormers/signage; chimney still reads small in render. Footprint fit remains below bar, so HELD despite geometry gains.
