# Architecture & Design Overview

```
                      +-----------------------------+
                      |   Historical Datasets       |
                      | matches.csv, deliveries.csv |
                      +--------------+--------------+
                                     |
                                     v
                      +-----------------------------+
                      |       src/data_loader       |
                      | (Schema Validation & Normal)|
                      +--------------+--------------+
                                     |
         +---------------------------+---------------------------+
         |                           |                           |
         v                           v                           v
+-----------------+         +-----------------+         +-----------------+
| team_analysis   |         | batsman_analysis|         | bowler_analysis |
| & head_to_head  |         | & match_phases  |         | & toss_impact   |
+--------+--------+         +--------+--------+         +--------+--------+
         |                           |                           |
         +---------------------------+---------------------------+
                                     |
                                     v
                      +-----------------------------+
                      |      src/visualization      |
                      |   (Matplotlib & Seaborn)    |
                      +--------------+--------------+
                                     |
                      +--------------+--------------+
                      |                             |
                      v                             v
           +--------------------+         +--------------------+
           |   output/graphs/   |         | output/insights.txt|
           |     (PNG Plots)    |         | (Executive Report) |
           +--------------------+         +--------------------+
```

## Module Structure
- `src/data_loader.py`: Raw CSV ingestion, caching, and franchise mapping.
- `src/team_analysis.py`: Win rates, defending vs chasing ratios, and season counts.
- `src/head_to_head.py`: Bilateral match statistics between rival franchises.
- `src/batsman_analysis.py`: Scoring records, boundary rates, strike rates, and averages.
- `src/bowler_analysis.py`: Wicket counts, economy rates, and best bowling hauls.
- `src/match_phases.py`: Powerplay, middle, and death overs segmentation.
- `src/toss_impact.py`: Decision preferences and toss-to-win correlation.
- `src/venue_analysis.py`: Ground scoring averages and venue chasing bias.
- `src/visualization.py`: Publication-ready charts with franchise color palette.
- `src/insights_generator.py`: Formatted textual executive summaries.
