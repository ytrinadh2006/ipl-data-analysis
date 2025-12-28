# 🏏 Indian Premier League (IPL) Data Analytics

[![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12-blue?logo=python)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![CI Build](https://img.shields.io/badge/CI-Passing-brightgreen?logo=github-actions)](https://github.com/ytrinadh2006/ipl-data-analysis)
[![Code Style](https://img.shields.io/badge/Code%20Style-PEP8-black)](https://pep8.org)

An end-to-end cricket analytics framework that examines **1,095 IPL matches** and **260,000+ ball-by-ball deliveries** spanning from the inaugural 2008 edition through 2024.

---

## 📑 Table of Contents
- [📌 Key Highlights](#-key-highlights)
- [📊 Visual Gallery](#-visual-gallery)
- [🏗️ Project Architecture](#-project-architecture)
- [🚀 Quick Start & Installation](#-quick-start--installation)
- [💻 CLI Usage](#-cli-usage)
- [🧪 Running Tests](#-running-tests)
- [📈 Key Insights Summary](#-key-insights-summary)
- [👨‍🎓 Author](#-author)

---

## 📌 Key Highlights
- **Franchise Domination**: Multi-year win trends and winning percentage across all franchises.
- **Batting Efficiency**: Analysis of Orange Cap leaders, boundary percentages, and Strike Rate vs Average.
- **Bowling Mastery**: Economy rates, Purple Cap wicket counts, and death overs containment.
- **Match Strategy**: Statistical impact of toss decisions and chase-vs-defend success rates.
- **Venue Profiles**: Ground-level scoring patterns and venue chasing advantages.

---

## 📊 Visual Gallery

### Top Teams by Total Match Wins
![Team Wins](output/graphs/team_wins.png)

### Win Percentage of Top Franchises
![Win Percentage](output/graphs/win_percentage.png)

### All-Time Leading Run Scorers (Orange Cap)
![Top Batsmen](output/graphs/top_batsmen.png)

### All-Time Leading Wicket Takers (Purple Cap)
![Top Bowlers](output/graphs/top_bowlers.png)

### Batsman Efficiency: Strike Rate vs Average
![Batsman Efficiency](output/graphs/batsman_efficiency.png)

### Impact of Winning the Toss
![Toss Impact](output/graphs/toss_impact.png)

### Chasing vs Defending across Stadiums
![Venue Analysis](output/graphs/venue_analysis.png)

---

## 🏗️ Project Architecture

```
ipl-data-analysis/
├── .github/workflows/       # Automated GitHub Actions CI pipeline
├── data/                    # Matches and ball-by-ball delivery datasets
│   ├── matches.csv
│   └── deliveries.csv
├── docs/                    # Technical documentation and data dictionary
│   ├── architecture.md
│   └── data_dictionary.md
├── output/                  # Generated artifacts
│   ├── graphs/              # High-resolution charts (PNG)
│   └── insights.txt         # Automated executive statistical summary
├── src/                     # Core analytical modules
│   ├── data_loader.py       # Data loading, validation, and franchise mapping
│   ├── team_analysis.py     # Team wins, win rates, and defending vs chasing
│   ├── head_to_head.py      # Bilateral rivalry analysis
│   ├── batsman_analysis.py  # Run scoring, strike rates, and boundary metrics
│   ├── bowler_analysis.py   # Wicket counts, economy rates, and bowling spells
│   ├── match_phases.py      # Powerplay, Middle, and Death overs breakdown
│   ├── toss_impact.py       # Toss decision trends and match correlation
│   ├── venue_analysis.py    # Stadium chasing advantages and scoring profiles
│   ├── visualization.py     # Plotting engine using Matplotlib & Seaborn
│   └── insights_generator.py# Report generation module
├── tests/                   # Automated unit test suite
│   ├── test_data_loader.py
│   └── test_analysis.py
├── main.py                  # Command-line interface runner
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation
```

---

## 🚀 Quick Start & Installation

```bash
# 1. Clone the repository
git clone https://github.com/ytrinadh2006/ipl-data-analysis.git
cd ipl-data-analysis

# 2. Install dependencies
pip install -r requirements.txt
```

---

## 💻 CLI Usage

Execute the pipeline using `main.py`:

```bash
# Run the complete analysis pipeline (Loads data, generates all plots, prints summary, exports report)
python main.py --all

# Display team analytics only
python main.py --team

# Display player leaderboards only
python main.py --player

# Generate all charts into output/graphs/
python main.py --viz

# Export text report into output/insights.txt
python main.py --report
```

---

## 🧪 Running Tests

The test suite validates data loading integrity and statistical metric calculations:

```bash
python -m unittest discover tests
```

---

## 📈 Key Insights Summary

- **Most Successful Franchises**: Mumbai Indians (144 wins) and Chennai Super Kings (138 wins) lead the all-time victory charts.
- **Orange Cap Standard**: Virat Kohli leads the all-time run tally with over 8,000 runs, followed by Shikhar Dhawan and Rohit Sharma.
- **Purple Cap Standard**: Yuzvendra Chahal tops the wicket charts with 200+ dismissals, leading spinners in the tournament.
- **Toss Advantage**: Winning the toss translates to a match win in **~51.2%** of games, demonstrating that cricket skill overrides toss advantage.
- **Chasing Dominance**: Teams chasing have won **~53.8%** of decisive matches, reflecting the strategic evolution toward fielding first in T20s.

---

## 👨‍🎓 Author

**Trinadh Reddy**  
- GitHub: [@ytrinadh2006](https://github.com/ytrinadh2006)  
- Email: ytrinadh2006@gmail.com
