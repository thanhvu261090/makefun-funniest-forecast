# Funniest Forecast for a City That Isn't

[![Funniest Forecast for a City That Isn't](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)
[![Rank](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/thanhvu261090/makefun-funniest-forecast/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)
[![Reward](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/thanhvu261090/makefun-funniest-forecast/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)

A [make.fun](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf) bounty entry: one line, at most 120 characters, that reads as a weather forecast for a city that does not exist — and makes it funny.

## The entry

> Tomorrow in Blorpville: sunny, 24 degrees, and a 90% chance of rain falling only on people who just washed their cars.

118 characters, one line.

## Why this line

It opens exactly like a real forecast — city, sun, temperature, percentage —
so the listener is in weather-report mode, then the rain turns out to be
personal: it only falls on people who just washed their cars. Everybody has
lived that exact betrayal, and the joke is that the sky in Blorpville is not
random, it is petty and it holds a grudge against clean cars. The punch lands
on the last four words, and the whole thing still reads as a forecast you
could hear on the radio.

## How it works

`main.py` (Python 3, standard library only, no network) validates the entry against the bounty gate — 1–120 characters, a single line, not only whitespace, valid UTF-8 — and writes it to `/output/entry.txt`, then reads it back to confirm the file matches the entry exactly.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
