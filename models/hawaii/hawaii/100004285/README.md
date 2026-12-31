---
nrhp_ref: '100004285'
name: Fujino, Matsujiro, Property
state: hawaii
county: Hawaii
city: Honoka'a
address: 45-3390 Mamane St.
gers_id: 85db8210-4736-4a2e-b358-c844d26ff786
status: finished
held_reason: null
lon: -155.463070575
lat: 20.077238375
eave_height_m: 4.0
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004285.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004285.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004285
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: f05b2e23-9355-4c7e-8168-c3e167dc94cf
  judge_agent: 4cd270a7-17db-42f6-b6d6-092ce4246cdb
  fix_agent: ee00a409-8924-4bba-958d-af3bb63e04db
  rejudge_agent: bfbe1b11-d0b9-45bf-8f02-8fca665125d6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.463070575
  lat: 20.077238375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000069a78bb9d06e63c0b85a272ec7133440eea710d9d16e63c0277a2af1ca13344000581d39d26e63c0bf23cf9ac41334405f07ce19d16d16e63c0a8379d9c013344069a78bb9d06e63c0b85a272ec7133440
  bbox:
  - -155.463162
  - 20.0771614
  - -155.4629791
  - 20.0773154
publishable: true
---

# 100004285 - Fujino, Matsujiro, Property

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
below. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

Section 7 read; nomination photos in Text PDF viewed (Photos PDF placeholder). L-shaped commercial/residential, 2,810 sq ft total: 7-bay Mamane commercial front, modest false front with modillion cornice over center+Hilo spaces, lower shed-roofed former barber shop Waipio side, green totan pent awning full facade, transom bank, pale-green shiplap/clapboard, front-facing totan gable; residential section behind parallel to Hilo-side access road, basement+main levels, lanai with X-pattern railing, 2x2 double-hung sash.

## Match decision

REASSIGNED: queue-top 5d1a5940 is the residential wing behind, not the streetfront. Commercial footprint is 85db8210 (15.7 m front, east side exposed to access road per photos/text); residential 5d1a5940 included as second FOOTPRINTS entry and modeled behind (gap = hallway/lanai link). Combined footprint ~2,930 sq ft vs stated 2,810 sq ft. Identity confidence: high.

## Stages

1. Massing: footprint-rooted body/roof form as documented in sculpt.py.
2. Openings/features: documented (or labeled inferred) doors/windows/awning/porch features.
3. Materials/refinement: trim bands, brackets/columns/steps, palette.

## Palette / heights

Eave 4.0 m, total 7.4 m (see sculpt.py docstring for basis;
Overture height/floors were null for the chosen footprint unless noted).

## Gaps

Residential roof form (hip) from photos, text silent. Lanai X-railing approximated with rail posts. Carport noncontributing, not modeled.

## Stage 5 (judge fix round, re-judge pending)

Largest discrepancy fixed: the residential wing is re-massed to its
footprint (5d1a5940 spans u=-4.42..4.44, v=9.6..23.2 in this frame;
modeled u=-4.3..4.3, v=10.2..22.8 instead of 7.0x12.5 m) and lowered —
main level 1.7-5.0 m over a basement exposed only on the rear/Waipio slope
sides, wide-eaved (0.7 m overhang) grey/brown hip roof to 6.2 m total
(was 6.1 m walls + green hip to 7.4 m reading as a separate tall house),
attached to the commercial block by a widened hallway/lanai link as the L
leg. Roof colours corrected throughout: grey/brown totan for commercial
gable, barber shed and residence; green reserved for the pent awning
(accent). Lanai now has a true X-pattern railing (crossed diagonal rails
per bay, with posts and lanai roof) on the Waipio side. Residence openings
placed per Section 7 instead of generic sash on all elevations: 2x2 sash
on lanai/Hilo sides, rear sliding window + sash, small basement windows.
Front: 7-bay rhythm and false front over center+Hilo kept; doorways
recessed with jambs/head, kick plates under display windows, transom bank
restricted to center+Hilo, 'M. Fujino 1925' sign field added; barber-shop
shed stays lower without false front. Quality verdict unchanged (HELD,
judge mean 3.10); re-judge pending.

## Judge reviews

# Judge review — 100004285 Fujino, Matsujiro, Property

Judge identity: independent judge (did not sculpt). This agent did not sculpt
this building; review is against nomination evidence and the candidate model
only. No sculpt.py/README/index files were edited by the judge.

Evidence basis: Section 7 + summary read in cached Text PDF; Photos PDF is a 1,965-byte placeholder PNG, so embedded nomination Photos #2, #3, #8, #9, #10 in the Text PDF were viewed (Mamane facade, Hilo side, residence makai/Waipio sides, courtyard lanai). Render.png plus opposite/azimuth re-renders viewed; wall colour from sculpt palette/texture.

## Scores (0-5, 0.5 steps)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / colour | 2.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.10** |

Verdict: **HELD** (pass bar: mean >= 3.5, no category < 3, footprint fit >= 3).

Category notes: Massing: commercial front + barber shed + rear residence present, but residence scale/attachment/roof form off. Openings: 7-bay front, transoms, Hilo awning windows good; residence generic. Features: modillion cornice, awning, lanai present in outline; X-rail/sign missing. Materials: pale-green walls right, green roofs wrong (photos grey/brown; green is the awning). Footprint: reassigned commercial 85db8210 + residential 5d1a5940, combined area near stated 2,810 sq ft; residence rectangle underfills its rotated footprint.

## Regression / detail pass

Commercial bay rhythm is regular and largely correct; residence windows are over-regularized generically on every elevation. Silhouette: false-front/barber-shed step correct at front, but residence height/roof colour dominate the rear silhouette incorrectly. X-railing simplified to posts is a named-feature loss.

## Largest discrepancy

Residential wing reads as a separate tall two-story house (6.1 m walls, green hip roof to 7.4 m, centered behind the commercial block with a low link) rather than the joined L-shaped residence in Photos #8-#10: pale-green, wide-eaved grey/brown roof, basement level only partly exposed on the slope, lanai with X-pattern railing along its Waipio side, and its Hilo wall continuing the commercial building's Hilo/access-road alignment.

## Specific fix instructions (next round)

1. Re-mass the residence against its footprint (modeled 7.0x12.5 m vs footprint ~8.8x13.6 m in uv) and the photos: lower apparent height, expose basement only where slope/photo show it, align/attach it as the L leg, and replace the green hip with the photographed wide-eaved grey/brown roof form; commercial gable roof likewise grey totan, green reserved for the pent awning.
2. Model the lanai as an actual X-pattern railing (crossed rails, not a post rail) on the correct side with its roof/posts, and place residence 2x2 sash/rear sliding windows per Section 7 instead of generic regular sash on all sides.
3. Front: keep 7-bay rhythm and false front over center+Hilo only, but recess the documented doorways (2nd and 5th bays from Hilo), add kick plates/transom bank only over center+Hilo, and add the 'M. Fujino 1925' sign field; barber-shop shed section should stay lower and without false front as modeled.

## Re-Judge (stage-5, independent — did not sculpt or fix)

Evidence re-read: cached nomination Text PDF Section 7 (Photos PDF is a
1,965-byte placeholder; embedded photos as noted above) or, where marked,
not-digitized status. Viewed `render.png`, an opposite-elevation re-render
from `candidate.gltf` (hash-identical to `rounds/stage-5.gltf`), and
stage-3 front/opposite for regression. No sculpt.py/README/index edited.

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / colour | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.50** |

Verdict: **PASS** (pass bar: mean >= 3.5, no category < 3, footprint fit >= 3).

Stage-5 fix verified: residence re-massed to its footprint and lowered (main 1.7-5.0 m, basement exposed only rear/Waipio, wide-eaved grey/brown hip to 6.2 m vs stage-3's 7.4 m green-hip separate-house read), widened hallway/lanai link as the L leg, true X-pattern lanai railing visible in opposite elevation, residence openings per Section 7; roofs corrected to grey/brown totan with green reserved for the pent awning; front doorways recessed, kick plates, transom bank restricted to center+Hilo, sign field added, barber shed lower without false front. Regression vs stage-3: 7-bay front rhythm regular and retained; generic all-elevation residence sash removed, not added to.

Largest remaining discrepancy: Residence still reads somewhat detached/floating at the link in the front iso and its basement exposure is minimal on the Hilo side; wall pale-green is palette/texture only (renderer shows neutral), so materials credit rests on roof/awning colour correction. Borderline pass.
