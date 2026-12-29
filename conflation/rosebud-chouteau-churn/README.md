# Rosebud + Chouteau churn 2026-12-28 — unmatched Tier B not in index (3+3)
Rosebud: 90000086 BLE Hall, 90000087 Forsyth Water Pumping Station,
94001068 Ingomar Public School. Chouteau: 80002407 Fort Benton Engine House,
76001121 Grand Union Hotel, 80002410 Lonetree (main house only).
Phase 1: per-target envelope = NRHP point expanded 1 km (whole-county
envelopes not fetched; recorded per entry). Latest Overture discovered via
stac.overturemaps.org at run start: 2026-12-16.0 (queue was 2026-11-18.0),
actually range-read buildings/addresses/places (phase1.json + phase1b.json
exact-address/name reassignment search inside envelopes).
All 6 FINISHED manual-only publishable, assumptive flagged; 0 held.
Key reassignments: BLE 909c8459 NW of 280 S 7th house (NRHP pt on 6th Ave);
Ingomar f0d646cb L-plan 403 Second Ave (nearest house + gymnasium rejected);
Engine a1dcaef5 named Chamber Of Commerce 1421 Front (NRHP pt at bridge,
footprint-fit judge 2.5 borderline); Grand Union bedbec01 named Grand Union
Hotel containing hotel place (NRHP pt 220m SW); Lonetree b1b182d8 main house
(barn/cabin clusters rejected). Pumping nearest 0ffb28fa accepted.
Census: rosebud 11->14 entries all finished; chouteau 8->11 (10 finished,
1 pre-existing held 80002409 untouched).
Nomination PDFs cache-first sequential in cache/ (no 429), Section 7 read,
photos viewed. Bespoke pipeline/manual/<ref>.py, renders 1-3 + REVIEW.md in
pipeline/manual-review/. Reviewer = same-agent critical judge (depth 2/2,
NOT independent). No site/manifest/other county touched, no push.
county_index validate: rosebud/chouteau hashes/files OK; global validate
FAILED only on other counties' in-progress parallel churn unindexed files
(big_horn/cascade/gallatin/glacier/sanders/stillwater).
