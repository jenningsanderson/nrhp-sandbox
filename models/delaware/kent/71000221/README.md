---
nrhp_ref: '71000221'
name: Matthew Lowber House
state: delaware
county: kent
city: Magnolia
address: E of Main St. (U.S. 113A)
gers_id: e9d1ab92-6a70-4fa4-841d-2e3c23c9bb4a
overture_version: 4
status: held
lon: -75.48008613
lat: 39.072510199999996
eave_height_m: 5.9
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000221.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000221.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000221
anchor:
  lon: -75.48008613
  lat: 39.072510199999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000c04ea03eb8de52c016889e94498943401849168bbade52c0dfc4909c4c8943401715ccf3bbde52c0e68d38094a8943405994c8f4bade52c0c375d6b84889434059c2da18bbde52c06a1668774889434042864490b9de52c0b258d471468943407db5fef1b9de52c071b1fdbf458943405a9d9ca1b8de52c0788e1205448943407358d06ab7de52c01233fb3c4689434048d3eaf5b8de52c01defe94548894340c04ea03eb8de52c016889e9449894340
  bbox:
  - -75.4802217
  - 39.0723883
  - -75.4799449
  - 39.0726505
publishable: false
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d7afbbfd-a711-4b89-8432-617b90599456
  judge_agent: 8d79aab9-92a9-4181-bad0-7c905fbc29dd
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000221 — Matthew Lowber House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Two-story-and-attic three-bay brick house, one room deep, c.1774 date in glazed headers on SE gable, Flemish bond now painted; two-story two-bay frame wing added at north gable end mid-19th c., doorway recut near new axis, box cornice extended with serpentine sawnwork bargeboard, ribbed tinned roof, segmental cellar arches, 9/9 and 6/9 sash, louvered upper shutters; moved intact 1980 to new site (Text Sec.7 + relocation addendum). Photos pp.1,3: weathered painted facade, 3 chimneys, small door hoods, attic gable windows.

## Match decision

Top candidate chosen by point-in-footprint score 90 dist 0, BUT footprint 292.2m2 / 26m stepped ML outline is far larger than photographed 5-bay house: modelled house sits in SW portion with rear ell into east lobe; footprint flagged oversize/merged, anchor unverified.
Chosen GERS e9d1ab92-6a70-4fa4-841d-2e3c23c9bb4a v4, score 90.0, dist 0.0 m,
area 292.2 m2, Overture height 3.162977933883667, name None,
evidence ['point-in-footprint', 'dist 0.0m']. NRHP point [-75.48007425199995, 39.07257893700006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.48008613, 39.072510199999996), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: bays/doors/windows per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, cornices,
   chimneys/dormers/portico as documented.

Heights: eave 5.9 m, total 9.6 m. Eave 5.9/ridge 8.8m (2 stories+attic, photo), chimneys 9.6; Overture height 3.16m not used.
Uncertainties: unseen elevations follow documented bay rhythm; inferred
splits and any footprint problems are stated in the match decision and
sculpt.py docstring. Status held pending independent judge.

Stage 5 (fix round, judge HELD 3.0, footprint 2.0): invented 5.6x7.0 m
rear ell deleted; east merged-footprint lobe left unfilled except small
documented rear lean-to at frame (north) end (1.6x2.5 m, shed roof).
Related: second frame-wing facade door + door hood (photo p.1), louvered
upper shutters on all 5 facade bays, segmental cellar openings at facade
base, attic gable lights shrunk to small paired windows. Render checked:
ell silhouette gone, main 5-bay block + lean-to only. Awaiting re-judge.

## Judge reviews

# Judge — 71000221 Matthew Lowber House (independent, did not sculpt)

Final scores: 3.0/3.5/3.0/3.5/2.0 = 3.0
Verdict: HELD
Largest discrepancy: Invented 5.6x7.0 m rear ell into the east footprint lobe — no such ell in nomination text/photos (only a small rear lean-to at the frame end), added to fill an oversize footprint.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: confident this is the Lowber House (point-in-footprint, 5-bay 2-story-and-attic form), but the 292.2 m2 stepped ML footprint is far larger than the photographed house (modelled main block ~98 m2); anchor unverified. Main block itself is recognisable: continuous gable over 3-bay painted-brick + 2-bay frame wing, regular 5-bay facade with central door and hood, 3 chimneys, attic gable windows, dark ribbed-tin roof colour. Deductions: spurious rear ell distorts massing/silhouette; no louvered shutters, serpentine bargeboard reduced to a plain band, no segmental cellar arches/windows, second door hood missing, two attic windows per gable vs. the small single/paired lights photographed. Wall texture is not shown by the flat renderer (tan default); materials judged on sculpt.py painted-brick palette + brick texture. Regression check: openings are regular, no irregular-window regression; silhouette error is the ell, not ornament. Fix round should delete/shrink the ell to the documented lean-to and accept unfilled merged-footprint area rather than inventing volume.

## Re-judge stage 5 (KR3, separate judge, did not sculpt/fix)
Re-judge scores: 3.5/4.0/3.5/3.5/2.5 = 3.5
Verdict: HELD
Largest discrepancy: 292.2 m2 merged ML footprint is ~3x the modelled house, east lobe now honestly unfilled but placement/anchor within it remains unverified.
footprintProblem: merged
Justification: Stage-5 fix verified in render (candidate == stage-5): invented rear ell deleted, only small documented rear lean-to at frame end remains; second frame-wing door + hood, louvered upper shutters on all 5 facade bays, segmental cellar openings, and shrunk paired attic gable lights all added per Photos pp.1/3. Massing 3.5 — continuous gable over 3-bay brick + 2-bay frame wing now reads correctly. Openings 4.0 — regular 5-bay rhythm, two doors, no regression/irregularity. Features 3.5 — 3 chimneys, door hoods, box cornice; serpentine sawnwork bargeboard still a plain band, glazed-header date absent. Materials 3.5 — painted-brick/trim frame distinction and dark ribbed-tin roof plausible (renderer flat). Footprint 2.5 (up from 2.0 for honesty) — still merged/oversize, most of east lobe empty, anchor unverified; below pass floor despite mean 3.5. Identity: confident Lowber House, point-in-footprint; wrong-building not a concern, footprint extent is.
