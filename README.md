<a href="https://wouldyouturnoffai.com"><img src="images/early-version.gif" alt="The ballot and the live count, with sample numbers" width="520"></a>

<sub>An early version, with sample numbers. The real count is below and on [the site](https://wouldyouturnoffai.com).</sub>

**[WouldYouTurnOffAI.com](https://wouldyouturnoffai.com)** asks the whole world one question: would you turn off AI right now? This is its open data, updated every day.

**[Add your vote →](https://wouldyouturnoffai.com)**

## What this is

- **One question.** Yes, turn it off. No, keep it on.
- **One vote each.** No sign-up and no name. You can't change your answer later.
- **Live results.** Everyone sees the count move. After voting, you also see how each country voted.
- **The reasons.** Voters can say why, from a list or in their own words, and talk in an anonymous world chat.
- **Your own number.** Every voter gets one, like "voter no. 3 from Portugal".

It opened on 23 December 2026.

## Where it stands

<a href="https://wouldyouturnoffai.com"><img src="images/result.svg" alt="Would you turn off AI right now? Current result" width="100%"></a>

<!-- numbers -->
**739 votes** through 2026-12-25. **80.2%** would turn it off, **19.8%** would keep it on.

| Country | Turn it off | Keep it on | Votes |
|---|--:|--:|--:|
| 🇺🇸 United States | 82.2% | 17.8% | 331 |
| 🇮🇱 Israel | 66.2% | 33.8% | 68 |
| 🇬🇧 United Kingdom | 85.1% | 14.9% | 67 |
| 🇨🇦 Canada | 86.4% | 13.6% | 59 |
| 🇩🇪 Germany | 84.0% | 16.0% | 25 |
| 🇳🇱 Netherlands | 77.8% | 22.2% | 18 |
| 🇦🇺 Australia | 81.2% | 18.8% | 16 |
| 🇫🇷 France | 100.0% | 0.0% | 10 |
| 🇸🇪 Sweden | 71.4% | 28.6% | 7 |
| 🇳🇴 Norway | 50.0% | 50.0% | 6 |
| 🇦🇹 Austria | 80.0% | 20.0% | 5 |
| 🇪🇸 Spain | 80.0% | 20.0% | 5 |
| 🇬🇷 Greece | 100.0% | 0.0% | 5 |
| 🇮🇹 Italy | 80.0% | 20.0% | 5 |
| 🇷🇸 Serbia | 80.0% | 20.0% | 5 |
| 🇸🇬 Singapore | 60.0% | 40.0% | 5 |
| 🌍 Other countries | 76.5% | 23.5% | 102 |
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
- **Small numbers are grouped.** A country with fewer than 5 votes on a day is counted under `other`, so no single vote can be picked out. If a whole day's `other` is still under 5, it is left out.
- **There is nothing personal here.** No names, addresses, devices or chat messages.

## Use it

Free to use, with credit to WouldYouTurnOffAI.com, under [CC BY 4.0](LICENSE). If you make something with it, open an issue and show us.
