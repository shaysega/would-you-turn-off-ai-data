<a href="https://wouldyouturnoffai.com"><img src="images/result.svg" alt="Would you turn off AI right now? Current result" width="100%"></a>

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

<!-- numbers -->
**38 votes** through 2026-12-23. **84.2%** would turn it off, **15.8%** would keep it on.

| Country | Turn it off | Keep it on | Votes |
|---|--:|--:|--:|
| 🇮🇱 Israel | 80.6% | 19.4% | 31 |
| 🌍 Other countries | 100.0% | 0.0% | 7 |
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

## The site

<img src="images/screenshot.png" alt="The ballot, the live count and the world chat" width="100%">

<img src="images/phones.png" alt="The page on a phone, before and after voting" width="60%">

<sub>These screenshots use sample numbers. The real count is at the top of this page and on [the site](https://wouldyouturnoffai.com).</sub>

### How it started

An early version, back when it was called "Off or on". The numbers in it are samples, not real votes.

<a href="images/early-version.mp4"><img src="images/early-version.gif" alt="A few seconds of the early version, with sample numbers moving" width="60%"></a>
