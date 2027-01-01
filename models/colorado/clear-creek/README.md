# Clear Creek County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-clear-creek-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 24 · sculpt scripts: 10 · census refs without sculpt: 14
- Index counts: `{"entries": 24, "finished": 0, "held": 10, "queued": 0, "unmatched": 14, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [66000243](66000243/README.md) | Georgetown Schoolhouse | Georgetown-Silver Plume | `c47824a0-29b3-4093-8523-0691ff88573b` | held | HELD | 3.2 |
| [70000155](70000155/README.md) | Toll House | Georgetown | `6fde2d23-58f8-4b50-9319-3041b8210ac3` | held | HELD | 2.6 |
| [71000213](71000213/README.md) | Ore Processing Mill and Dam | Georgetown | `dd5716b9-d4be-4366-a5d6-c8a68ce07369` | held | HELD | 2.8 |
| [72000267](72000267/README.md) | Hamill House | Georgetown | `30778567-b4a2-4efd-b096-0d75a521b4a3` | held | HELD | 3.1 |
| [73000464](73000464/README.md) | Alpine Hose Company No. 2 | Georgetown | `7cb14720-140b-4647-9cba-e1ef1251dedf` | held | HELD | 2.7 |
| [73000465](73000465/README.md) | Grace Episcopal Church | Georgetown | `742c4a2c-ef95-4f7a-b1d2-d59b57acd309` | held | HELD | 2.9 |
| [92001845](92001845/README.md) | Mint Saloon | Empire | `803ff656-3d68-4e34-b97e-7b63fdd16149` | held | HELD | 2.5 |
| [93000201](93000201/README.md) | Peck House | Empire | `46818dba-c786-4591-8325-417e57e2d53b` | held | HELD | 2.7 |
| [96000201](96000201/README.md) | Dumont School | Dumont | `37780e53-67e8-447e-b2e1-0a3b776f9708` | held | HELD | 2.8 |
| [98000176](98000176/README.md) | Methodist Episcopal Church | Idaho Springs | `49b0bfb8-5846-4e44-b237-92430d053352` | held | HELD | 2.7 |

## Census refs without a sculpt script yet

- 09000250 Mill City House — status unmatched, held: no defensible footprint: nearest candidate 263.4m score 0
- 70000154 Hotel de Paris — status unmatched, held: no defensible footprint: nearest candidate 286.2m score 0
- 70000909 Georgetown Loop Railroad — status unmatched, held: structure: tier S, never forced into a building footprint
- 71000214 Lebanon and Everett Mine Tunnels — status unmatched, held: structure: tier S, never forced into a building footprint
- 71000215 Silver Plume Depot — status unmatched, held: no defensible footprint: nearest candidate 228.2m score 18.5
- 72000268 McClellan House — status unmatched, held: no defensible footprint: nearest candidate 76.3m score 0
- 78000836 Argo Tunnel and Mill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000885 Evans-Elbert Ranch — status unmatched, held: no defensible footprint: nearest candidate 122.2m score 30.0
- 84000801 Idaho Springs Downtown Commercial District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000193 Miner Street Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 95000109 Echo Lake Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95000110 Summit Lake Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98000173 Hose House No. 2 — status unmatched, held: structure: tier S, never forced into a building footprint
- 98000174 Bryan Hose House — status unmatched, held: structure: tier S, never forced into a building footprint
