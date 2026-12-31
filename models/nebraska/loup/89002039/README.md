---
nrhp_ref: '89002039'
name: Pavillion Hotel
state: nebraska
county: loup
city: Taylor
address: Main St. Square
gers_id: f87f51cc-ae71-4e52-8f0e-90227b8b8fc2
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; low-margin/reassigned match, see README
lon: -99.37922944
lat: 41.77149305
eave_height_m: 6.4
total_height_m: 9.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002039.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002039.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002039
sculpt: sculpt.py
anchor:
  lon: -99.37922944
  lat: 41.77149305
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c00000013b2987d43d858c0d2dcafa7c2e244405a44b9d944d858c0c6a4bf97c2e244407ea76ed344d858c06d03d259c1e2444053dad1ee46d858c0fc8fa740c1e24440171e45e746d858c02d488ecfbfe2444089f02f8246d858c0aac596d4bfe24440ac53e57b46d858c05d5c99a6bee24440dcc3149b45d858c0ec1681b1bee24440cb44b69844d858c010913fbdbee2444048c2be9d44d858c021109ebfbfe244409c397f6e43d858c003c9e0cdbfe2444013b2987d43d858c0d2dcafa7c2e24440
  bbox:
  - -99.3793294
  - 41.7714432
  - -99.3791157
  - 41.7715654
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; low-margin/reassigned match, see README
  sculptor_agent: a4c4f479-d114-4831-94ff-11531fc3cd57
  judge_agent: 83dfc71f-0236-4fa3-b4ce-aeb8d8f1d7e1
  fix_agent: c897f948-edaa-41f5-9711-25568de17a12
  rejudge_agent: 40be9ec9-1ef6-4ac0-89da-0276ee954ed3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89002039 — Pavillion Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: judge HELD (see JUDGE.md); stage-5 fix applied, awaiting re-judge.

5. Fix round: Judge HELD 3/3/3/4/3=3.2, largest discrepancy: mansard read as shallow double hip. Stage-5 fix: steep near-vertical lower mansard frustum (6.4-9.3 m) + shallow upper hip to 9.85 m; full-length pedimented dormers five south aligned with bays, three west, one east, north dormers removed (undocumented); unverified ridge chimneys removed (none in Photo 1/Section 7); ground-floor main-wall windows added behind porch. Identity still held (twin candidates).

## Evidence (Section 7 read; Photos PDF viewed)

1880s two-story frame hotel, full attic under patterned-shingle mansard with pedimented dormers matching second-floor fenestration, 42x55 ft rectangular latitudinal block, widest facade south, enclosed one-story porch (skirt roof) south/west in photo, one-story kitchen wing. Photo 1 (SW view) viewed: south 5 bays, west 4 bays, dormers south/west.

## Match decision

Chosen f87f51cc score36.0 dist4.0m area156.8 bbox17.7x13.5m vs nomination 55x42ft (16.8x12.8m); rejected nearer 8965bd73 score36.4 dist3.6 area151.3 bbox13.6x11.1 (too small both dims, west neighbour). No margin on score; identity by dimension convergence, identity_held.
Chosen GERS `f87f51cc-ae71-4e52-8f0e-90227b8b8fc2` v4, score 36.0, dist 4.0 m,
area 156.8 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-99.37922944, 41.77149305), never the NRHP point
(-99.37937521699996, 41.771479449000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.8×12.8 m frame (u east, v north), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, dormers/chimneys/porch/signage as documented; lettering not modelled.

Heights eave 6.4 m / total 9.85 m from nomination form, story count and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.86, 0.84, 0.79, 1], ROOF [0.42, 0.4, 0.38, 1],
ACCENT [0.25, 0.27, 0.3, 1], texture clapboard, from evidence/photo tones.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, for 09000904, photos embedded in the Text PDF; Photos PDF not digitized).

## Judge reviews

# Judge — 89002039 Pavillion Hotel (independent judge ne1-1, did not sculpt)

Scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: the mansard reads as a shallow double-hip roof rather than the steep patterned-shingle mansard with full-length pedimented dormers that defines the attic story in Section 7 and Photo 1.
footprintProblem: unsure-match

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Evidence compared: nomination Section 7 text and Photos PDF Photo 1 (south/west facades, facing northeast) from cache-ne1-1, against a fresh render of candidate.gltf and the sculpt specification. Wall colour in the isometric render is the renderer's texture-default tan; materials scored from the sculpt palette/texture (pale clapboard, grey roof), not the render tint.

Critique: Two-story frame block, enclosed south/west porch with skirt roofs, kitchen wing, five south and four west upper bays, and dormers on all slopes are present and proportioned plausibly (eave 6.4 m / total 9.8 m). But the lower mansard slope is too shallow and the dormers too small/sparse against the photo (south dormers should match the second-floor fenestration), so the silhouette is a hip-roofed block, not Second Empire. Ground-floor main-wall openings behind the porch are largely absent; porch windows/door carry that level. Two ridge chimneys are not clearly evidenced in Photo 1/Section 7 excerpt and should be verified or removed in a fix round. Footprint dims (17.7x13.5 m bbox) converge on the nomination 55x42 ft, but the twin-candidate choice had no score margin (36.0 vs rejected 36.4), so identity remains held; porch/wing extend beyond the ML footprint.

Regression/detail check: window rhythm is regular with no irregular/overlapping openings; dormers are pedimented forms, not spires/statues; no signage modelled (none prominent in evidence); chimney count is the unverified silhouette detail flagged above.
Fix direction: steepen the lower mansard slope, enlarge/align south dormers with the five bays, verify chimneys.

## Re-judge (independent, did not sculpt/fix; stage-5)

Final scores: 4/3/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: identity remains unverified between twin candidates (chosen 36.0 vs rejected 36.4, dimension convergence only), and the enlarged dormers now read boxy/protruding rather than flush pedimented dormers in the steep mansard.
footprintProblem: unsure-match

Regression/detail check vs stage-3: steep near-vertical lower mansard, five south dormers aligned to bays, ground-floor windows behind porch, and removal of unverified chimneys/north dormers all address the prior largest discrepancy with no added unevidenced complexity; window rhythm stays regular, no signage/statue/spire invented. Still below pass bar on mean; porch/kitchen-wing detail remains crude against Photo 1.
