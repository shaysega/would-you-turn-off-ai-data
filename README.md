<a href="https://wouldyouturnoffai.com"><img src="images/result.svg" alt="Would you turn off AI right now? Current result" width="100%"></a>

One question for the whole world. This is the open data behind **[WouldYouTurnOffAI.com](https://wouldyouturnoffai.com)**, updated every day.

**[Add your vote →](https://wouldyouturnoffai.com)**

## Where it stands

<!-- numbers -->
Voting has just opened. The first numbers arrive after the first full day.
<!-- /numbers -->

<img src="images/countries.svg" alt="Share of votes by country" width="100%">

## The files

| File | What's in it |
|---|---|
| [`data/daily.csv`](data/daily.csv) | Votes per day and country |
| [`data/countries.csv`](data/countries.csv) | Totals per country, most votes first |

`turn_it_off` and `keep_it_on` are counts of votes. Dates are in UTC. Countries use two-letter ISO codes.

```python
import pandas as pd
votes = pd.read_csv("data/daily.csv")
votes.groupby("date")[["turn_it_off", "keep_it_on"]].sum().cumsum().plot()
```

## Before you quote it

- **This is an open poll, not a scientific survey.** People choose to take part, so it shows what voters think, not what the world thinks.
- **One vote per device is the aim, not a guarantee.** There is no login. Repeat votes and bots are blocked where we can, and some will get through.
- **Where the link is shared matters.** A post in one community can move a country's numbers for a day.
- **Small countries are grouped.** Until a country has 5 votes it is counted under `other`, so no single vote can be picked out.
- **There is nothing personal here.** No names, addresses, devices or chat messages.

## Use it

Free to use, with credit to WouldYouTurnOffAI.com, under [CC BY 4.0](LICENSE). If you make something with it, open an issue and show us.
