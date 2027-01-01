---
nrhp_ref: '02001742'
name: Bank of Surrency
state: georgia
county: appling
city: Surrency
address: 80 Hart St.
gers_id: e193551f-9b2b-44c3-b014-2fe5bf6332df
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; thin-margin assumptive match, score 30.1 margin 0.4, identity
  unsure (final judge identity_held; no leaveOffMap)
lon: -82.198555
lat: 31.724648
eave_height_m: 4.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001742.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001742.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001742
sculpt: sculpt.py
anchor:
  lon: -82.198555
  lat: 31.724648
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004f57772cb68c54c0904df2237eb93f408cbd175fb48c54c0f67af7c77bb93f402de92807b38c54c0d87e32c687b93f40fd169d2cb58c54c0d7169e978ab93f404f57772cb68c54c07689eaad81b93f4044c362d4b58c54c011c4793881b93f404f57772cb68c54c0904df2237eb93f40
  bbox:
  - -82.198619
  - 31.724545
  - -82.198427
  - 31.724771
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; thin-margin assumptive match, score 30.1 margin 0.4, identity
    unsure (final judge identity_held; no leaveOffMap)
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02001742 — Bank of Surrency

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged 3/2/2/3/2 = 2.40 HELD (JUDGE.md, footprintProblem: unsure-match); stage-5 fix awaiting re-judge.

## Evidence

1911 one-story rectangular brick bank, flat roof, slight stepped parapet with round blind arches along cornice, unpainted brick, cast-concrete coping/lintels/sills/water table, square hood with enlarged keystone and two 1911 medallions on front, central double door flanked by narrow windows in photo 1, side windows with square hoods photos 2. Photos 1-2 viewed.

## Match decision

Chosen nearest score 30.1, dist 9.9m, area 276.1m2; assumptive <=25m, identity_held, margin only 0.4 over 93.4m2 rectangle east which is too shallow for the deep side elevation in photo 2; chosen 11.1m front x 21.7m depth fits front/side proportions, west-front notch flagged.
Chosen GERS `e193551f-9b2b-44c3-b014-2fe5bf6332df` v2, score 30.1, dist 9.9 m,
area 276.1 m², Overture height 4.183088779449463, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity confidence: assumptive nearest, identity_held (thin margin).
Anchor = footprint ring vertex-mean (-82.19855500, 31.72464800), never the NRHP point [-82.19852136999998, 31.72445601800007].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -20.9°), roof/tower/portico massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices/parapets, chimneys, porch/portico/steps, dormers/discs as documented; lettering not modelled.
5. Fix (judge largest): flat roof behind full parapet+coping, stepped front parapet raised/widened (to 5.6 m), five blind-arch cornice arches in wall material, enlarged trim 1911 medallions, square hood with enlarged keystone, side elevation rebuilt to six hooded windows per side (was sparse).

Heights eave/total per front matter from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference: medallion numerals not modelled; thin-margin identity_held match unchanged.
Mapillary not used — NPS text/photos
were sufficient, or (courthouses) photos not digitized and labelled text-only.

## Judge reviews

# Judge review - 02001742 (Georgia j-ga12, independent judge, local only)

Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: stepped parapet, blind-arch cornice, square hood/keystone and 1911 medallions are absent/token and side elevation has only three sparse windows
footprintProblem: unsure-match

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7 + photos in cache-ga12 (text-only where noted), candidate.gltf render, README match decision. Sculpt.py not edited by judge.

Long one-story rectangular brick mass and central front door flanked by narrow windows read against Photo 1, but Photo 2's deep side rhythm, cast-concrete coping/lintels/water table and front hood are largely missing; roof reads as a sloped slab not flat behind parapet. Unpainted brick palette is plausible. Thin-margin assumptive match (30.1, margin 0.4, identity_held); chosen depth fits better than east rectangle but identity remains unsure.
Regression/detail check: Windows regular, no irregular overlap; no signage/medallion lettering invented. Add parapet/cornice and surveyed side bays.

## Re-judge — rj-ga12 (separate agent, stage-5 candidate = stage-5.gltf, hash-verified)

Final scores: 3/2/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Stepped parapet/medallions are present but small at the render edge, and the rebuilt six-window hooded side rhythm and blind-arch cornice still do not read — side elevation remains sparse/clipped.
footprintProblem: unsure-match

Evidence: Re-read Section 7 in cache-ga12 (1911 one-story rectangular unpainted-brick bank, flat roof, slight stepped parapet, round blind arches along cornice, cast-concrete coping/lintels/sills, square hoods on west side, water table, front square hood/enlarged keystone and two circular 1911 medallions) and viewed Photos 1-2. Fresh render /tmp/rj-ga12/02001742-cand.png viewed vs stage-3; candidate.gltf md5 matches rounds/stage-5.gltf.
Critique: Massing/roof 3 — long rectangular mass with flat roof behind parapet/coping and stepped front parapet is now correct in form. Openings/bays 2 — six hooded side windows per side are coded, but only a few read in render and others are clipped/tiny; front door/windows are edge-on. Features 2 — medallion discs, hood/keystone and parapet exist, blind-arch cornice is wall-material and effectively invisible, cast-concrete water table/lintels token. Materials/color 3 — unpainted brick/cast-concrete palette plausible, washed pale. Footprint fit 2 — thin-margin assumptive match (30.1, margin 0.4, identity_held); depth fits photo proportions better than the east rectangle, identity remains unsure.
Regression/detail check: Windows regular where visible, no medallion numerals/signage invented. Next fix: verify identity; make blind arches, water table and the full hooded side rhythm legible in render.
