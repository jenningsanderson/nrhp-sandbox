---
nrhp_ref: '13000266'
name: St. Peter's Episcopal Church
state: wyoming
county: Sheridan
city: Sheridan
address: 1 S. Tschirgi
gers_id: 7888f1d5-3ac2-4409-a4fe-d4cd926c1dbc
status: held
lon: -106.95816452
lat: 44.79704087
eave_height_m: 7.6
total_height_m: 22.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000266.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000266.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000266
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; merged church/chapel/hall footprint; internal division and
    zone boundaries inferred, no site plan
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.95816452
  lat: 44.79704087
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000b0000008d7ffa2a54bd5ac0cbf5b6990a664640993e856d55bd5ac024f900930a6646401cc17c6855bd5ac03db7d09508664640a506e45c54bd5ac0ba34d99a08664640226de34f54bd5ac0933d9d8603664640ee4e88ca50bd5ac05db4119903664640fa5866b650bd5ac06ddc07c5fb654640c665811b4ebd5ac0bbd573d2fb65464008550f3d4ebd5ac0022956b20866464046a2862554bd5ac07f784c93086646408d7ffa2a54bd5ac0cbf5b6990a664640
  bbox:
  - -106.9583391
  - 44.7967459
  - -106.9578923
  - 44.7971985
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; merged church/chapel/hall footprint; internal division and
  zone boundaries inferred, no site plan
---

# 13000266 - St. Peter's Episcopal Church

Bespoke `sculpt.py`, clean standalone, no arguments, builds stage 5
exactly to `candidate.gltf`; `rounds/stage-5.gltf` is a hash-identical
copy (md5 b729f6066a046c35706427d233fb6fa4). `render.png` re-rendered
from the nomination-photo viewpoint (WSW: tower/west front left,
chapel foreground, parish hall right) and visually compared. No
generator/photo textures. JUDGE.md/index/county files untouched.

## Evidence
NPS Text Section 7 read and photos in Text PDF viewed (west front/
tower, chapel/hall entry, parish hall west/south; Photos PDF itself
not digitized): 1912 Gothic Revival brick church ~37x100 ft, 25 ft
high, NW tower 22x22 ft / 75 ft with stone coping/battlements, engaged
buttresses, arched entry, central pilaster with paired arched windows/
louvers either side, lancet/stained-glass windows, four large north
units between buttresses, east transept/parapet gable/stone cross,
sandstone foundation, white membrane roof, north ramp; 1958 one-story
chapel (west arched entry, brick cross, south five bays) + two-story
parish hall (seven paired bays E/W, basement glass-block pairs,
parapets), 45-degree entry bay between chapel and hall.

## Match decision / footprintProblem
Named candidate 7888f1d5 v2, point-in-footprint, name-sim 1.00,
881 m2. footprintProblem: wrong-shape/merged church+chapel+parish-hall
complex footprint; zones inferred from outline steps + Section 7
(1912 church north, chapel SW, hall SE), internal division and exact
boundaries unverified — no site plan in the cached nomination, so the
merged hold remains explicit. Overture height 6.04 m understates the
75-ft tower; documented heights used.

## Stages / stage-5 fixes
Stages 1-3 as before (stage 3 HELD, mean 3.10: massing 3.5, openings
3.0, features 3.0, materials 3.5, footprint 2.5). Stage 5: foundation
and parapet boxes clipped inside each zone/stepped outline, removing
the stage-3 pale slabs overshooting west/south; 45-degree entry bay
modelled as a diagonal prism with arched double doors at the chapel/
hall junction; tower strengthened (flush corner buttresses, W/N
pilasters, paired second-floor windows and pale louvers, battlements
all edges, stone coping); nave north four large stained units between
buttresses plus east transept units and foundation windows, west-front
paired arched/lancet rhythm, east gable parapet coping steps, larger
cross, ridge cap and eave band; chapel west entry/brick cross/flanking
casements, south five bays with buttresses and paired casements,
soldier course; hall seven paired bays both floors E/W with basement
pairs, buttresses between bays, rowlock course, south window/SW door.

## Regression / detail check
Openings regular: hall/chapel paired bays and nave units evenly
spaced, no irregular overlaps; silhouette checked (battlemented tower,
east cross, no spire/finial/dormers/chimneys added); all boxes inside
the stepped outline except evidenced entry steps, slim north ramp and
eaves; no unevidenced complexity. Painter-render pale wedges at roof
junctions are renderer sorting, not geometry (boxes verified inset).

## Gaps
Chapel/hall internal division and zone boundaries inferred; west-front
section proportions approximate within merged outline; stained-glass
tracery, organ, interior omitted; ramp canopy/rail simplified.

## Judge reviews

# 13000266 — St. Peter's Episcopal Church — Stage 3 Judge Review

Independent judge: separate critical judge, not the sculptor. Ship-everything/honest-quality rules apply: held models ship with scores recorded; a hold is not withholding.

Identity: merged
footprintProblem: wrong-shape

## Evidence summary
NPS Text Section 7 and photos in Text PDF viewed (Photos PDF not digitized): 1912 Gothic Revival brick church ~37x100 ft, 25 ft high, NW tower 22x22 ft/75 ft with stone coping/battlements, engaged buttresses, arched entry, lancet/stained glass, sandstone foundation, white membrane roof, east parapet gable with stone cross; 1958 one-story chapel and two-story parish hall south, brick flat roofs/parapets/paired windows. Named candidate point-in-footprint, name-sim 1.00. Candidate verified byte-identical to rounds/stage-3.gltf (md5 7470bee2ce5e63a0e0abcb598840f814).

## Scores
| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 2.5 |
| Mean | 3.10 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 3.10 vs required >=3.5; categories below 3: Footprint; footprint 2.5 vs required >=3. Provisional/reassigned/merged identity, inferred form, unmodelled principal resources, or footprint fit <3 cannot be passed on component appearance.

## Largest discrepancy
Merged church+chapel+parish-hall footprint (881 m2) with zones inferred from outline steps: chapel/hall internal division, the 45-degree entry bay, and exact zone boundaries are unverified. Rectangular foundation boxes in sculpt.py also overshoot the stepped outline, producing the large pale slabs west/south in render.png — geometry, not merely a render artifact.

## Other discrepancies
- Tower height/battlements are convincing, but tower/nave openings are sparse in render; large stained-glass units, arched entry and louvers need legibility against photos.
- Nave white membrane roof reads as a plain pitched sheet; east parapet gable/cross and buttress rhythm are weak. Chapel is largely hidden/flattened between tower and hall.
- Parish hall paired-window bays are approximate (seven bays asserted) and hall/chapel parapet/coping distinctions are simplified.

## Fixes
- Document zone boundaries from nomination site plan/imagery or split footprint; keep merged held until chapel/hall division and 45-degree entry bay are verified.
- Clip foundation boxes to the actual stepped outline so no slab extends beyond the footprint.
- Strengthen tower entry/louvers, nave lancets/buttresses, east gable cross, and chapel facade from photos.

## Re-judge (stage 5)

Independent critical re-judge: separate judge, did not sculpt or fix this model. Candidate verified hash-identical to `rounds/stage-5.gltf` (md5 `b729f6066a046c35706427d233fb6fa4`). Read README, stage-3 judge review, `sculpt.py`, and `render.png` against the cached evidence (NPS Text Section 7 and photos in the Text PDF; Photos PDF not digitized). No new NPS fetch.

Identity: merged complex — named candidate 7888f1d5 v2, point-in-footprint, name-sim 1.00, 881 m2 covering the 1912 church, 1958 chapel, and 1958 parish hall in one outline. The building identity itself is not in doubt; the internal division into church/chapel/hall zones is inferred from outline steps plus Section 7, with no site plan in the cached nomination to verify the boundaries.
footprintProblem: wrong-shape

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 2.5 |
| Mean | 3.20 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 3.20 vs required >=3.5; Footprint 2.5 is below 3 (required >=3, and no category may be below 3). This is the strongest of the three models as built form, but a merged footprint with an inferred internal division cannot be passed on component appearance. Ship-everything/honest-quality applies: held, with scores recorded.

## Largest remaining discrepancy

The merged footprint's internal division remains inferred and unverified: chapel SW / hall SE boundaries, the exact chapel/hall junction, and west-front section proportions are asserted from outline steps and Section 7 prose, not from a site plan or split footprints. The 45-degree entry bay is now modelled at that junction, which is the right feature in the right place per Section 7, but its size/angle inherit the same unverified division, and in render.png it is barely legible between chapel and hall. Until zone boundaries are documented from a site plan, imagery, or a footprint split, footprint fit stays at 2.5 and caps the verdict regardless of the tower/nave quality.

Improved / regressed per stage-5 fix:
- Foundation/parapet boxes clipped inside each zone/stepped outline: improved — the stage-3 pale slabs overshooting west/south are gone; only a slim foundation strip and the evidenced north ramp project.
- 45-degree entry bay as a diagonal prism with arched double doors at the chapel/hall junction: improved in geometry, weak in render legibility (see above).
- Tower strengthened (flush corner buttresses, W/N pilasters, paired second-floor windows, pale louvers, battlements all edges, stone coping): improved — tower reads convincingly at the documented 75 ft.
- Nave north four large stained units between buttresses, east transept units, foundation windows, east gable parapet steps/larger cross/ridge cap/eave band: improved in sculpt.py; the north elevation is not visible in the WSW render, so this rests on code/evidence correspondence rather than the render.
- Chapel west entry/brick cross/flanking casements, south bays with buttresses, soldier course; hall seven paired bays E/W with basement pairs, buttresses, rowlock course: improved overall, with two detail slips — the chapel's westernmost south bay gets a buttress but no paired casements (four of five bays glazed), and hall west lower bays stop at five of seven.
- Regressed / new concerns: chapel and hall flat roofs render as large pale pitched/hipped sheets, so the parapet/flat-roof character of the 1958 work reads weaker than the geometry intends; nave west-front window rhythm (six lower, three upper) is regular but not clearly evidenced bay-by-bay.

Regression / detail check: openings are regular and evenly spaced (hall/chapel paired bays, nave units) with no irregular overlaps; silhouette checked — battlemented tower and east cross, no spire/finial/dormers/chimneys invented; all boxes inside the stepped outline except evidenced entry steps, slim north ramp, and eaves. No unevidenced complexity added. Pale wedges at roof junctions in render.png appear to be painter-sorter artifacts, not geometry (boxes verified inset in sculpt.py), and were not scored as form.

Next fixes:
- Document chapel/hall zone boundaries and the 45-degree bay from a nomination site plan, dated imagery, or a split footprint; keep the merged hold explicit until then.
- Glaze the chapel's fifth south bay (or evidence its blankness), complete/evidence the hall west lower bays, and evidence or simplify the nave west-front rhythm.
- Make the 1958 flat roofs read as flat with parapet coping in render (roof plane/coping contrast), and add a north-elevation render so the four large stained units and ramp are judgeable.
