# Verification plan

Pass conditions are in srs.md. Baselines and targets were fixed on 27 December 2026.

- Route quality: mean excess at most 5% and below nearest neighbour; 200 selections of 10 sites, seed 42; repeat with OSRM distances.
- Response time: 95% of 100 ten-site requests within 2 s on the deployed server.
- Trip planning time: median at least 30% lower than a general online map with a list of sites; five participants, order of tools alternated.
- Source-checked sites: 24 of 24 (7 of 24 on 27 December 2026).
