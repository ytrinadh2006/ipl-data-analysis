# Changelog

All notable changes to the **IPL Data Analysis** project are documented in this file.

## [1.0.0] - 2025-12-28
### Added
- **Data Ingestion Engine**: Automated loader for 1,095 matches and 260k+ deliveries with schema validation.
- **Franchise Normalization**: Historical franchise name resolution (Delhi Capitals, Punjab Kings, RCB).
- **Analytical Modules**:
  - Team win percentages, season match distributions, and defending vs chasing ratios.
  - Head-to-head franchise rivalry records.
  - Batting analytics: Orange Cap leaderboard, boundary contribution rates, and strike rate vs average.
  - Bowling analytics: Purple Cap leaderboard, economy rates, and record bowling spells.
  - Match phases: Powerplay (0-5), Middle (6-14), and Death (15-19) segmentations.
  - Strategic dynamics: Toss decision correlation and stadium chasing advantages.
- **Visual Suite**: Publication-ready charts rendered with official franchise color branding.
- **Reporting System**: Automated generation of `output/insights.txt` and executive summaries.
- **CLI Runner**: Interactive and flag-based entrypoint `main.py`.
- **Quality Assurance**: Comprehensive unit tests and automated GitHub Actions CI workflow.
