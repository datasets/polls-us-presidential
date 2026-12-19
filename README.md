Donald Trump's approval averaged 41% across his first term, and it was above his disapproval only until early February 2017: by FiveThirtyEight's daily average of all polls, he started at 46% approve against 41% disapprove, fell to a low of 36% in December 2017 and left office at 39% against 58%. This dataset keeps that daily average, every 2020 and 2024 presidential general-election poll FiveThirtyEight collected, and the approval polls of Trump's second term to March 2025, archived after ABC News closed FiveThirtyEight in March 2025.

## What stands out

- **Trump's first-term approval barely moved**: between 36% and 48% for four years, and between about 39% and 45% for most of it.
- **The 2020 polls overstated Biden's lead more than the 2024 polls overstated Harris's.** In a simple average of national polls ending in the last two weeks of each race, Biden led by 8 points and Harris by 1; Biden won the popular vote by about 4.5 points and Trump won it by about 1.5.
- **About 5,400 separate surveys, plus daily tracking releases.** 2,400 polls for 2020 and 3,000 for 2024, national and in every state, many asking several matchups, including hypothetical ones; counting each daily release of a rolling tracking poll, the file holds nearly 8,000.
- **Trump started his second term with polls slightly more approving than not**: 49% approve against 46% disapprove on average across 84 questions in 73 polls from 19 January to 4 March 2025.

## Data

- `data/trump-approval-2017-2021.csv`: FiveThirtyEight's daily estimate of Trump's approval and disapproval, with its uncertainty range, for all polls, polls of voters and polls of adults, 23 January 2017 to 20 January 2021.
- `data/general-election-polls.csv`: one row per candidate per poll question for the 2020 and 2024 presidential general elections (34,873 rows), with the pollster, sponsor, method, fieldwork dates, sample, population, FiveThirtyEight's pollster grade and a link to the release. State is "National" for national polls. Matchups FiveThirtyEight marked as hypothetical are flagged, as are daily releases of rolling tracking polls (each release is a separate poll id, so filter them out to count distinct surveys), and for Maine and Alaska the ranked-choice round is given. The internal-poll flag is blank where FiveThirtyEight did not record it.
- `data/approval-polls-2025.csv`: the 84 approval questions (73 polls) of Trump's second term that FiveThirtyEight had collected by 4 March 2025.

These are FiveThirtyEight's files with columns renamed and selected, codes spelled out (population, yes/no flags) and dates in ISO format; nothing else is changed. The poll averages quoted above are simple means of poll questions, not FiveThirtyEight's weighted model. `archive/approval_polllist-2017.csv` is the 2017 poll list this repository held before.

## Source and licence

FiveThirtyEight (ABC News): its [Trump approval](https://projects.fivethirtyeight.com/trump-approval-ratings/) topline and its presidential [polls page](https://projects.fivethirtyeight.com/polls/) data files. ABC News shut FiveThirtyEight down in March 2025 and the files now redirect, so these come from the Internet Archive's Wayback Machine copies of 6 March 2025 (links in `datapackage.json`, files in `archive/`). FiveThirtyEight's [polls README](https://github.com/fivethirtyeight/data/tree/master/polls) lists these files, and it released its data under the [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/) licence ([fivethirtyeight/data](https://github.com/fivethirtyeight/data)); please credit FiveThirtyEight. The polls themselves belong to the pollsters named in each row.

## Upkeep

Frozen snapshot: FiveThirtyEight stopped publishing on 5 March 2025, so these files will not change. `python3 scripts/build.py` rebuilds the three CSVs from `archive/`.
