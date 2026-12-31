---
nrhp_ref: '93000037'
name: Rialto Theater
state: wyoming
county: Natrona
city: Casper
address: 102 E. Second St.
gers_id: e1f85e4e-694e-4b1a-9a5c-38ae2b52e084
status: finished
held_reason: null
footprint_problem: none
lon: -106.324938725
lat: 42.8489688
eave_height_m: 10.2
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000037.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000037.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000037
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.324938725
  lat: 42.8489688
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000050000002db0c744ca945ac0e0ec7b79a66c45403feda64aca945ac01124a58faf6c4540d2890453cd945ac02966738baf6c4540f6ecb94ccd945ac0f82e4a75a66c45402db0c744ca945ac0e0ec7b79a66c4540
  bbox:
  - -106.325032
  - 42.8488299
  - -106.3248455
  - 42.8491077
publishable: true
---

# 93000037 - Rialto Theater

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SW view) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary (NPS sufficient). Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos from shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed (1989 Collier: south front, SW corner front+west side, west side+rear, Rialto Barber Shop at north end of west side). 1921 New Lyric, remodelled 1922 Dubois & Goodrich; rectangular 50x100 ft brick, two very tall stories, substantial parapet above tar-and-gravel flat roof, storefronts south+west, east abuts neighbour, north on alley. South upper three bays: two large picture windows flanked by 1/1 double-hung topped with three stationary panels, middle triple 1/1; decorative brickwork above windows, metal primary+secondary cornice egg-and-dart/dentil oversized brackets, brick parapet. Metal marquee wraps south+west (west full length), triangular neon blade sign SW corner marquee to above parapet. West eight bays, ground 8 windows + 4 doors, barbershop original storefront north end, upper six contrasting inset brick panels emulating windows, cornice carried round, parapet last 2/3 different-colour brick. South ground altered: two double doors, 1960s stone infill SW corner, cigar/jewelry stores.

## Match decision / footprintProblem evidence

Weak candidate 103d4e8f (score 7.8) near the NRHP point (-106.3196, 42.8486) **rejected**: that point is ~440 m east of 102 E. Second St. Reconciled by address: Section 7 + photos put the theatre at the Second/Center corner, and the Overture-named 'Rialto Theater' footprint e1f85e4e (found under Townsend Hotel 83004303 candidates, where it was correctly rejected as a neighbour across 2nd St) sits at that SW corner, 15.2x30.6 m = documented 50x100 ft. Accepted reassigned. footprintProblem: none. Anchor unverified; NRHP point discrepancy flagged for coordinator.

## Stages

1 Massing: 50x100 ft block, flat roof behind parapet. 2 Openings: south three-bay upper + ground doors/storefronts/stone infill, west ground 8 windows/4 doors/barbershop, six inset panels, rear sparse. 3 Materials: primary+secondary cornices, brackets, parapet band, different-colour west parapet, marquee wrap + fascia, blade sign, sign panel. Render (SW) viewed: marquee wrap, blade sign, west inset panels and south bays read against SW photo.

## Palette / heights

Dark red-brown brick, grey tar/gravel roof, near-black marquee/sign. Heights photo-estimated: cornice 10.2 m, parapet 11.6 m, blade sign ~14.2 m.

## Gaps / unmodelled complex members

Neon lettering, leaded-glass (covered), egg-and-dart detail not modelled; blade sign is a box approximation of the triangular sign; east party wall blank as documented. No Mapillary needed.

## Judge reviews

# Judge review — 93000037 Rialto Theater (Natrona County, WY)

Independent judge: a separate agent who did not sculpt this model, judging
stage 3 critically against the README's nomination Section 7 summary and
photo list, `sculpt.py`, `render.png` (SW), and `rounds/`. Extra scrutiny
applied to the reassigned footprint identity.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
candidate.gltf == rounds/stage-3.gltf verified identical (sha256
beb6cc2407e5e2b75b2623b163dfdb3c61ed3256ffa4a456e2bcf7c785bd26dd, cmp clean).
Pale wall wash in render is a render artifact; coded dark red-brown brick
[0.40,0.25,0.19] scored as coded.

| Category | Score |
|---|---:|
| Massing | 4.0 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.0 |
| Footprint | 4.0 |
| **Mean** | **3.60** |

Verdict: **PASS** — pass-bar assessment: passes (mean 3.60 >= 3.5, no
category < 3, footprint 4.0 >= 3).

## Evidence checked

README Section 7 summary + 1989 Collier photo list (south front, SW corner
front+west side, west side+rear, Rialto Barber Shop at north end of west
side): 1921/1922 rectangular 50x100 ft brick theatre, two very tall stories,
substantial parapet above tar-and-gravel flat roof, storefronts south+west,
east abuts neighbour, north on alley; south upper three bays (picture
windows flanked by 1/1 double-hung with three stationary panels above,
middle triple 1/1), decorative brickwork, metal primary+secondary cornice
with oversized brackets, metal marquee wrapping south+west (west full
length), triangular neon blade sign at SW corner rising above parapet; west
eight bays, ground 8 windows + 4 doors, barbershop storefront north end,
upper six contrasting inset brick panels, parapet last 2/3 different-colour
brick; south ground altered with stone infill at SW corner.

## Identity check

Reassigned identity, well evidenced. The weak candidate near the NRHP point
was correctly rejected: that point is ~440 m east of 102 E. Second St.
Chosen GERS e1f85e4e-694e-4b1a-9a5c-38ae2b52e084 is Overture-named 'Rialto
Theater', sits at the Second/Center SW corner described in Section 7, and
measures 15.2x30.6 m = documented 50x100 ft. Name, corner, and dimensions
converge; only the anchor is unverified and the NRHP-point discrepancy
should stay flagged for the coordinator.
footprintProblem: `none` (single allowed value).

## Largest discrepancy

The triangular blade sign is a thick square black column with a cap, not a
triangular blade — it dominates the SW corner silhouette in render.
Secondary: the six west inset panels and the different-colour west parapet
are pale cream trim, reading as applied panels/band rather than contrasting
brick; decorative brickwork above the south windows is likewise cream;
marquee fascia is a plain band with no lettering, and west ground
window/door spacing is a regularised invention within the documented counts.

## Regression / detail check

Stage 1 -> 2 -> 3: 50x100 ft block, flat roof behind parapet retained;
stage 2 adds south three-bay upper rhythm, ground doors/storefronts/stone
infill, west ground rhythm and inset panels (regular rectangular sash stay
regular, no panelization shards); stage 3 adds cornices/brackets, marquee
wrap, blade sign, parapet band without massing regression. Silhouette vs
photos: flat roof + parapet, marquee wrap, corner sign above parapet —
correct in kind, blade shape wrong in detail (counted above).

## Specific fixes (optional polish; not required for pass)

1. Rebuild blade sign as a thin triangular blade in the corner plane.
2. Recolour inset panels, west parapet section, and decorative brickwork to
   contrasting brick tones rather than cream trim.
3. Verify anchor / record NRHP-point discrepancy resolution in index.
