---
nrhp_ref: '87000785'
name: US Post Office--Buffalo Main
state: wyoming
county: Johnson
city: Buffalo
address: 193 S. Main St.
gers_id: 84e0789b-d734-439b-9604-577f58e96b7f
status: held
lon: -106.69756445
lat: 44.34494051
eave_height_m: 9.3
total_height_m: 10.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000785.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000785.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000785
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.69756445
  lat: 44.34494051
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000900000011d3742ca5ac5ac05b898a822a2c464062d9cc21a9ac5ac0ce1c925a282c4640e633ea6ba7ac5ac01ed2b9ec212c4640dc4f21b2a3ac5ac06b4f24f3232c464029eacc3da4ac5ac0f3881b01262c4640b9db9a19a2ac5ac0ecf3bd2b272c46400ca947bfa2ac5ac0e5fc039b292c46403595eaa7a4ac5ac098c11891282c464011d3742ca5ac5ac05b898a822a2c4640
  bbox:
  - -106.697823
  - 44.3447853
  - -106.6973938
  - 44.3450473
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
---

# 87000785 - US Post Office--Buffalo Main

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **HELD at stage 3 (mean 3.3, JUDGE.md); stage-5 fix round complete, PENDING-REJUDGE**. Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost (all 200,
no 429), Section 7 read, photos viewed; Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: 1928 two-story buff brick on raised basement, Indiana limestone detail, granite entry stairs; five-bay symmetrical front, slightly projecting central three bays, three semicircular-arched bays (pedimented limestone entry flanked by Palladian windows with sunburst/scalloped fan panels), small paired flat-arched upper windows over central bays, flat-arched end-wing windows both floors, plain frieze/dentils/molded cornice, alternating solid/balustraded parapet, flat tar roof, 1967 rear addition.
- Photos 1,3,5 viewed: front elevation with roundels, UNITED STATES POST OFFICE lettering, broad stairs; side bays; lower rear addition.

## Match decision

Top candidate `84e0789b` accepted: point-in-footprint, Overture name 'Buffalo Main Post Office', 559.6 m2, score 102.7. Outline reads cleanly at 20.7 deg: main block 20.5 m deep x 23.2 m front + centred rear addition. Anchor unverified.

## Stages

1. Massing: raised basement, two-story main block + projecting central front, flat roof/parapet, rear addition.
2. Openings/features: arched entry + Palladian windows, paired upper windows, end/side/rear bays, basement windows.
3. Materials/refinement: limestone cornice/frieze/dentils, balustraded parapet, roundels, pedimented frontispiece, lettering ticks, broad granite stairs, water table. Judged HELD, mean 3.3 (massing 3.5, openings/features/materials 3.0, footprint 4.0).
5. Fix round (pending rejudge): full-height brick raised basement (1.9 m, was thin dark plinth) lifting both storeys, limestone water table; monumental approach rebuilt as 5 granite steps + broad landing + 3 steps flanked by limestone buttresses with lamp standards; parapet rebuilt as continuous solid brick with coping and recessed limestone balustrade panels aligned to the 5 front / 3 side bays over strengthened frieze/cornice (no longer crenellation); paler buff brick; rear 1967 addition raised to second-storey sill line with documented south bays, single north bay, paired rear windows and centred loading platform/overhead door; paired upper windows corrected to 6 (pairs over the 3 arched bays), roundels between groups, Palladian sunburst fan discs. Regression check vs stage 3: front/side window rhythm regular, no counts lost. Candidate = stage 5, rendered from the ceremonial front (WSW, Photos 1/3 viewpoint) in `render.png`.

## Palette / heights

Paler buff brick, limestone trim, dark flat roof/sash. Basement 1.9 m, eave/cornice 9.3 m, parapet coping 10.05 m (photo proportion; Overture height 6.55 m reads low for two stories + raised basement).

## Gaps

- Fan/sunburst panels and lettering approximated as ticks; rear-addition fenestration partly inferred from Photo 5.

## Judge reviews

# Judge review — 87000785 US Post Office--Buffalo Main (stage 3)

Independent judge (not the sculptor), very critical. Evidence: nomination
Section 7 + Photos 1/3/5 from the NPS cache; stage-3 `render.png`
(rear/side oblique — the ceremonial front is not visible in the render).
Wireframe triangulation / X-window marks are render artifacts, not
geometry, and were not scored. Pass bar (SKILL.md): mean >= 3.5,
no category < 3, footprint fit >= 3.

Identity flag: CORRECT identity — point-in-footprint, Overture name
'Buffalo Main Post Office', main block + centred rear addition match
the outline. Anchor unverified (sculpt origin).

| Category | Score /5 |
|---|---|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 4.0 |
| **Mean** | **3.3** |

Verdict: HELD

## Largest discrepancy
The raised-basement civic presence is missing: Section 7/photos show
the two storeys lifted on a brick/limestone basement with a limestone
water table, approached by broad granite stairs (5 + 3 steps) flanked
by limestone buttresses with lamp standards. The render sits almost
flush on a thin dark plinth, so it reads as a plain two-storey block.
The alternating solid/balustraded parapet also reads as crenellation
(teeth around the roof edge) rather than limestone balustrade panels
aligned with the bays over a plain frieze/moulded cornice, and the
front's three semicircular arches / pedimented frontispiece / roundels
cannot be verified from the supplied rear render at all.

## Fixes (stage 5+)
1. Raise the basement to full height with water-table course; add the
   broad granite stair, landing, buttresses and lamp standards.
2. Rebuild parapet as alternating solid brick and recessed limestone
   balustrade panels aligned with bays; strengthen frieze/cornice band
   below it so it stops reading as crenellation.
3. Supply/verify a front render: three arched bays, Palladian windows
   with sunburst fan panels, pedimented entry, four roundels, paired
   upper windows over central bays, lettering.
4. Tone buff brick paler/less saturated; limestone trim lighter and
   continuous; rear 1967 addition up to second-storey sill line with
   its documented bays and loading platform/door at rear.
5. Check side elevations: three equally spaced bays both floors
   (south), single rear bay on north addition.

## Re-judge (stage 5)

Independent judge (not the sculptor/fixer), very critical. Evidence: SKILL.md judge loop, README, prior JUDGE.md, stage-5 `render.png`, `sculpt.py`, cached NPS Photo 1 / Section 7 summary. `candidate.gltf` verified byte-identical to `rounds/stage-5.gltf` (sha256 814476b9...). Triangulation not scored; parapet panels/discs/ticks are geometry.

Identity flag: correct (point-in-footprint, Overture-named Buffalo Main Post Office, main block + rear addition; anchor unverified).

| Category | Score /5 |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 4.0 |
| Mean | 3.4 |

Verdict: HELD

Pass-bar assessment: mean 3.4 < 3.5 fails narrowly; no category <3 and footprint 4.0 >=3 pass those limbs. Ship with honest quality noted.

## Largest remaining discrepancy
Front civic composition is now verifiable and much closer, but feature treatment still misreads: balustrade panels are black grille/teeth inserts on the parapet face rather than light limestone balustrades recessed between solid parapet sections, the Palladian sunburst fans are large white discs obscuring the arch heads, roundels are flat pale discs, and UNITED STATES POST OFFICE lettering is a row of black ticks. Buff brick and limestone remain too close in tone, so cornice/frieze/water table do not separate as in Photo 1.

Comparison vs stage 3 (mean 3.3, HELD): improved to 3.4; basement/stairs/front verification improved, parapet/disc detail regressed in colour/read. Prior fixes: (1) full raised basement/water table/granite stairs/buttresses/lamps — addressed, basement windows sparse on front. (2) parapet balustrade panels aligned to bays + frieze/cornice — alignment addressed, material/read not addressed (still crenellation/grille-like). (3) front render with arches/Palladian/pediment/roundels/paired uppers/lettering — addressed in presence, fan/roundel/lettering form weak. (4) paler buff/lighter limestone, rear addition raised with bays/loading — partly addressed; tones still merge, rear not verifiable in this render. (5) side three-bay rhythm / north rear bay — side rhythm addressed in render, rear bay not verifiable here.

Regression/detail check: five-bay front and three-bay side rhythms are regular; paired upper windows correctly grouped. No dormers/chimneys are documented silhouette features. Detail check fails on parapet balusters (black), sunburst discs, lettering ticks, tiny pediment/awning over entry, and lamp standards reading as black posts. Complexity added without tonal evidence is a defect.

Concrete next fixes: make balustrade panels light limestone with dark only as narrow shadow gaps, replace white fan discs with semicircular limestone fan panels inset in arch heads, shrink/relief roundels, replace lettering ticks with a subtle limestone inscription band (or omit ticks), separate buff brick vs limestone tones, enlarge pedimented frontispiece, add front basement windows; re-render front + rear.
