---
nrhp_ref: '100006354'
name: Kojiro Yamato Store and Garage
state: hawaii
county: Hawaii
city: Honoka'a
address: 45-3468 Mamane St.
gers_id: d939cc55-9e6b-42e6-a03f-9f34fd911ebb
status: finished
held_reason: null
lon: -155.46499504
lat: 20.078024
eave_height_m: 4.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006354.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006354.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006354
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 988907ee-26b9-41c0-8d04-42f4ba09fbb8
  judge_agent: 62c9cfb7-6c25-4d29-9e40-5c6560c1ead3
  fix_agent: 6a80705d-bfcd-45ac-a153-928e3ffb69bd
  rejudge_agent: 97ed4742-afa8-497e-b2c0-94a943a6e554
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.46499504
  lat: 20.078024
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000ce6b9159e26e63c012c7157200143440fa6b68b9e26e63c06fced25ff9133440e97c7896e06e63c0e3fdb8fdf2133440ec2e5052e06e63c010fae307f8133440bd7ca136e06e63c086f6fb0ffa133440ce6b9159e26e63c012c7157200143440
  bbox:
  - -155.4651763
  - 20.0779265
  - -155.4648698
  - 20.0781318
publishable: true
---

# 100006354 - Kojiro Yamato Store and Garage

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
below. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

NPS PDFs placeholder PNGs. Substitute: Hawaii DLNR state nomination PDF, Section 7 read and Photos 1-2 viewed. Four parts: Waipio Extension 12 ft frontage 1-story shed roof; Main Section 44 ft, 2 stories, 5 bays, canted central entry, 3-over-3 windows, 2nd-floor sash solo/pairs; Garage 42 ft with sliding barn doors + Light Testing Booth makai with understory. Shiplap false fronts, modillion cornice, totan awning full facade, totan roofs, cream paint (photo).

## Match decision

Queue-top d939cc55: 0.6 m, 378.3 m2, front edge 29.3 m = 96 ft vs documented 12+44+42=98 ft frontage - identity confirmed by dimensions. Footprint is the whole integrated building (not merged with neighbors); garage depth shallower with booth notch, as modeled.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/awning/porch features.
3. Materials/refinement: trim bands, brackets/steps, palette.

## Palette / heights

Eave 4.2 m, total 7.6 m (see sculpt.py docstring for basis).

## Gaps

Canted entry modeled flat; barn-door unequal leaves approximated; makai understory/slope not modeled (flat datum).

## Stage 5 (fix round, re-judge pending)

Judge HELD (mean 3.30): cornice/awning level confusion. Fixes: modillion
brackets moved from 4.62 m across the whole front to each section's own
false-front cornice (Extension 4.62, Main 7.47 just below its 7.6 m cornice,
Garage 5.22), placed proud of the false-front plane; totan awning is now one
continuous sloped plane (no sawtooth segmentation), lifted to 3.35-3.95 m so
the 3-over-3 bays, entry and barn doors read beneath it; canted central
entry modelled as a dark recess panel with a narrower door inside and angled
cheek panels framing the cant; barn doors are two unequal leaves (3.3 m +
2.1 m) with meeting stile and sliding track; second-floor sash is now
solo/pair/pair/solo (6 windows); garage roof changed to a hip (resolving the
gable-vs-hip-to-street contradiction in favour of the photo note); Light
Testing Booth tied to the garage massing with understory skirt, corner posts
and an east window — the makai slope itself is still not modelled (flat
datum simplification, flagged). Cream shiplap / weathered totan palette now
renders via baseColorFactor + light texture. Quality verdict unchanged
pending re-judge.

## Judge reviews

# JUDGE — 100006354 Kojiro Yamato Store and Garage

Independent judge (did not sculpt). Agent identity note: independent judge (did not sculpt) — separate critical judge per SKILL.md judge loop; sculptor's README/sculpt.py read for identity/footprint caveats only, geometry not edited. Viewed `render.png` plus an opposite-elevation render from `candidate.gltf` (judge-side flip of `pipeline/render_gltf_png.py` projection, saved outside repo) because the default isometric hides the principal facade.

## Evidence basis

NPS Text and Photos PDFs are both 1,965-byte placeholder PNGs, not digitized; no Section 7/VIEW photos in cache. Judged against substitute Hawaii DLNR state nomination Section 7 + Photos 1-2 as recorded in README/sculpt.py (12 ft Waipio Extension + 44 ft 2-storey 5-bay Main + 42 ft Garage = 98 ft; shiplap false fronts, modillion cornice, totan awning/roofs, canted entry, barn doors, Light Testing Booth).

## Scores (0-5, 0.5 steps)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / colour | 3.0 |
| Footprint fit | 4.5 |
| **Mean** | **3.30** |

Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Verdict: HELD

Below pass bar — ships with honest quality per SKILL.md, fix round required addressing largest discrepancy, then independent re-judge.

## Largest discrepancy

Cornice/awning level confusion: modillion brackets are placed at 4.62 m across the whole 29.3 m front — at awning/first-floor level on the 2-storey Main (false front to 7.6 m), not at its cornice — and the full-facade totan awning renders as a sawtooth of separate triangles occluding the storefront bays and canted entry.

## Footprint / identity

Excellent identity by dimension: footprint front 29.3 m = 96 ft vs documented 98 ft, 378.3 m2, 0.6 m match. Modelled rectangles ~345 m2 (garage shallower/booth notch) — acceptable but rear depth is approximated. Whole integrated building, not merged.

## Regression + detail pass

Window regularity: FAIL as rendered — upper sash and storefronts are dark slits/bowties under sawtooth awning. Silhouette: three false-front steps are correct and legible (strength); garage roof is a plain gable in code vs 'hip to street' comment — verify against photo, do not leave contradictory. Over-complication: 24 brackets at wrong level + segmented awning add noise; fewer, correctly placed details would score higher.

## Specific fix instructions (next round)

1. Move Main-section modillion brackets to just below its 7.6 m false-front cornice; give Extension/Garage brackets only at their own parapet levels (4.75/5.35 m) if evidenced.
2. Make awning one continuous sloped plane (no sawtooth panelisation) and lift/angle it so 3-over-3 bays, canted entry and barn doors read beneath it.
3. Model canted central entry as an actual cant/recess, and barn doors as two unequal leaves with a visible meeting stile/track, per Section 7.
4. Second-floor sash: render as regular solo/pair/pair/solo rectangles — currently bowtie fragments; check counts against Photos 1-2.
5. Light Testing Booth (makai, with understory) reads detached/floating in opposite render and understory/slope is unmodelled — connect it to garage massing or explicitly flag flat-datum simplification; walls should read cream shiplap, roofs totan (currently beige/dark grey).

## Re-Judge (stage-5 candidate, 2026-12-30)

Independent re-judge (did not sculpt or fix this model). NPS Text/Photos
in `.cache-nrhp-match/nps-hi/` re-checked: both 1,965-byte placeholder
PNGs, not digitized — no Section 7/photos; judged against the substitute
Hawaii DLNR Section 7 + Photos 1-2 evidence recorded in README. Viewed
`render.png` plus opposite-elevation render from `candidate.gltf`
(hash-identical to `rounds/stage-5.gltf`), and compared with stage-3
opposite render for regression.

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / colour | 3.5 |
| Footprint fit | 4.5 |
| **Mean** | **3.70** |

Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

### Verdict: PASS

Regression vs stage-3: no regression; the flagged defects are fixed as
rendered — modillion brackets now sit at each section's own false-front
cornice (Main brackets visible just below its parapet), the totan awning
is one continuous plane with storefront bays, canted-entry cheek and
barn doors legible beneath it, second-floor sash reads solo/pair/pair/
solo, garage roof is a hip, and the Light Testing Booth is tied to the
garage with understory skirt/posts. Cream shiplap / weathered totan
palette renders.

Largest remaining discrepancy: rear/side windows still render as dark
bowtie/X fragments in the opposite elevation, and the makai slope is
still a flat datum (booth understory is a skirt, not the slope). Shiplap
and totan corrugation are colour only — the panel grid dominates close
up. Identity/footprint remain the strength (29.3 m front vs documented
98 ft three-section frontage).
