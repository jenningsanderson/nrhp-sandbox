---
nrhp_ref: '00000755'
name: United States Post Office--Baxley, Georgia
state: georgia
county: appling
city: Baxley
address: 124 Tippins St.
gers_id: a65977dc-b9c6-46d3-b154-b022d217bc06
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; assumptive nearest match, score 28.5 dist 11.5m, not secure
  identity (final judge identity_held; no leaveOffMap)
lon: -82.35005775
lat: 31.7783039
eave_height_m: 5.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000755.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000755.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000755
sculpt: sculpt.py
anchor:
  lon: -82.35005775
  lat: 31.7783039
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000118aada0699654c019f329b638c73f40b90501e8669654c03ec10f1835c73f408a11d3cf659654c099011d9c3ec73f40fb253d67669654c0219d70653fc73f4049957208669654c03701e19e42c73f40e96ff893679654c02a7b01ac44c73f4036c588e9679654c0bb6f6bc141c73f407d5a457f689654c0198c118942c73f40118aada0699654c019f329b638c73f40
  bbox:
  - -82.350197
  - 31.7781539
  - -82.3499641
  - 31.7783916
publishable: false
footprint_problem: unsure-match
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
    iteration continues; assumptive nearest match, score 28.5 dist 11.5m, not secure
    identity (final judge identity_held; no leaveOffMap)
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000755 — United States Post Office--Baxley, Georgia

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged 2/3/2/3/3 = 2.60 HELD (JUDGE.md, footprintProblem: unsure-match); stage-5 fix awaiting re-judge.

## Evidence

1935-36 one-story Colonial Revival brick post office, flat roof with brick parapet, white marble coping/beltcourse, five-bay main facade with four large 12/12 sash, central double door flanked by fluted pilasters under broken pediment inscribed Baxley Ga., seven granite steps, six-bay sides, rear mailing platform/vestibule and tall exterior brick chimney west/rear. Photos 1-2 viewed (front and corner).

## Match decision

Chosen nearest candidate score 28.5, dist 11.5m, area 348.8m2; assumptive <=25m rule, identity_held. Rejected named 'Baxley Post Office' candidate 37.2m/1401.7m2 as the later larger facility south, and courthouse/church neighbours. Outline notch + rear central projection match mailing vestibule/platform.
Chosen GERS `a65977dc-b9c6-46d3-b154-b022d217bc06` v2, score 28.5, dist 11.5 m,
area 348.8 m², Overture height 4.934009075164795, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity confidence: assumptive nearest, identity_held.
Anchor = footprint ring vertex-mean (-82.35005775, 31.77830390), never the NRHP point [-82.34986173099998, 31.778236720000052].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -21.2°), roof/tower/portico massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices/parapets, chimneys, porch/portico/steps, dormers/discs as documented; lettering not modelled.
5. Fix (judge largest): huge dark pitched slab (box to TOTAL) replaced by thin flat roof inset behind brick parapet band (5.2-5.78 m) with white marble coping; marble beltcourse kept, fluted-pilaster boxes added flanking central door under broken pediment, front sash enlarged, six-bay sides regularised (0.10-0.90).

Heights eave/total per front matter from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference: eagle/lettering not modelled; assumptive identity_held match unchanged.
Mapillary not used — NPS text/photos
were sufficient, or (courthouses) photos not digitized and labelled text-only.

## Judge reviews

# Judge review - 00000755 (Georgia j-ga12, independent judge, local only)

Scores: 2/3/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: flat roof/parapet renders as a huge dark pitched slab swallowing the five-bay front, broken pediment and marble beltcourse
footprintProblem: unsure-match

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7 + photos in cache-ga12 (text-only where noted), candidate.gltf render, README match decision. Sculpt.py not edited by judge.

One-story brick mass, rear projection and tall chimney are present and side sash rhythm is attempted, but against Photos 1-2 the documented flat roof with brick parapet/white coping is not readable, central double door/fluted pilasters/broken pediment are token, and six-bay sides are irregular. Brick palette in code is right (render washes pale); eagle/lettering absent as flagged. Assumptive nearest match (28.5, 11.5 m, identity_held) with notch/rear projection convergence, not secure identity.
Regression/detail check: Windows mostly regular but side sizes vary; chimney present, no spire/statue or signage invented. Fix roof to flat parapet before ornament.

## Re-judge — rj-ga12 (separate agent, stage-5 candidate = stage-5.gltf, hash-verified)

Final scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: Flat roof/parapet now exists, but the dark roof plane still dominates and the five-bay front with broken pediment/fluted pilasters is at the render edge and not legible; side sash are clipped by wall triangulation.
footprintProblem: unsure-match

Evidence: Re-read Section 7 in cache-ga12 (one-story Colonial Revival brick, flat roof, brick parapet/white marble coping and beltcourse, five-bay front with four 12/12 sash, central double door/fluted pilasters/broken pediment, seven granite steps, six-bay sides, rear mailing platform/vestibule, tall exterior chimney) and viewed Photos 1-2. Fresh render /tmp/rj-ga12/00000755-cand.png viewed vs stage-3; candidate.gltf md5 matches rounds/stage-5.gltf.
Critique: Massing/roof 3 — pitched slab replaced by flat roof inset behind parapet/coping, rear projection and chimney present, but roof plane remains the dominant dark surface. Openings/bays 3 — front sash enlarged and six-bay sides regularised in code; only part of the side rhythm reads, several windows clipped. Features 3 — beltcourse, coping, pilaster boxes, steps and chimney present; broken pediment, eagle (missing in evidence) and lettering do not read. Materials/color 3 — brick/marble palette right in code, render washes pale. Footprint fit 3 — notch/rear projection converge with mailing vestibule/platform, but assumptive nearest match (28.5, 11.5 m, identity_held) is not secure identity.
Regression/detail check: Side windows now regular in spacing/size, no irregular-window regression; no signage/eagle invented. Next fix: verify identity, then make front pediment/pilasters and all six side bays render cleanly and lighten/thin the flat roof plane behind a stronger parapet.
