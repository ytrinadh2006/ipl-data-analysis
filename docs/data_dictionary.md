# Data Dictionary

### Matches Table (`data/matches.csv`)
| Column | Type | Description |
|---|---|---|
| `id` | Integer | Unique identifier for each IPL match |
| `season` | Integer | Calendar year of the IPL season |
| `city` | String | City where the match took place |
| `date` | Date | Date of match |
| `match_type` | String | League stage or playoff match |
| `player_of_match` | String | Name of player receiving the award |
| `venue` | String | Stadium name |
| `team1` | String | First team listed |
| `team2` | String | Second team listed |
| `toss_winner` | String | Winner of the toss |
| `toss_decision` | String | Choice to 'bat' or 'field' |
| `winner` | String | Match winner |
| `result` | String | 'runs', 'wickets', 'tie', or 'no result' |
| `result_margin` | Float | Numerical victory margin |

### Deliveries Table (`data/deliveries.csv`)
| Column | Type | Description |
|---|---|---|
| `match_id` | Integer | Foreign key referencing matches.id |
| `inning` | Integer | Innings number (1 or 2) |
| `batting_team` | String | Team batting |
| `bowling_team` | String | Team bowling |
| `over` | Integer | Over number (0 - 19) |
| `ball` | Integer | Ball number within over (1 - 6+) |
| `batter` | String | Striking batsman |
| `bowler` | String | Delivering bowler |
| `batsman_runs` | Integer | Runs scored from the bat |
| `extra_runs` | Integer | Extra runs |
| `total_runs` | Integer | Total runs scored on the delivery |
| `is_wicket` | Integer | 1 if dismissal occurred, else 0 |
| `dismissal_kind` | String | Method of dismissal |
