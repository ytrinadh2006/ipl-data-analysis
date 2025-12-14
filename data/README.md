# IPL Historical Dataset Schemas

This directory contains comprehensive historical IPL data from the inaugural 2008 season to 2024.

### 1. `matches.csv` (1,095 rows)
- `id`: Unique match identifier
- `season`: IPL season year
- `city`: Host city name
- `date`: Match date (YYYY-MM-DD)
- `match_type`: Group stage / Playoff / Final
- `player_of_match`: Name of the Player of the Match
- `venue`: Stadium name
- `team1`, `team2`: Participating teams
- `toss_winner`: Franchise that won the coin toss
- `toss_decision`: Decision ('bat' or 'field')
- `winner`: Match winning franchise
- `result`: Win type ('runs', 'wickets', 'tie', 'no result')
- `result_margin`: Numerical margin of victory
- `target_runs`, `target_overs`: Second innings chasing targets

### 2. `deliveries.csv` (260,920 rows)
- `match_id`: References `matches.id`
- `inning`: Innings number (1, 2, super over)
- `batting_team`, `bowling_team`: Active teams
- `over`: Over number (0 - 19)
- `ball`: Ball number within the over
- `batter`, `bowler`, `non_striker`: Active players
- `batsman_runs`: Runs scored off the bat
- `extra_runs`: Extras conceded (wides, noballs, legbyes, byes, penalty)
- `total_runs`: Total runs added to team score
- `extras_type`: Categorical label for extra runs
- `is_wicket`: Binary indicator of dismissal (0 or 1)
- `player_dismissed`, `dismissal_kind`, `fielder`: Dismissal details
