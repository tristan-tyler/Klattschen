# Klattschen

> Not the board game!

This tools is for generating from text, the phones for <https://github.com/tgies/klattsch>

## Pre-Requisites

1. [uv](https://docs.astral.sh/uv/getting-started/installation/)

2. Relies on the [phonemizer](https://pypi.org/project/phonemizer/) package specifically in the default mode which uses the espeak-ng binary

I used the following on MacOS

```bash
brew install espeak-ng
```

## Setup

```bash
git clone https://github.com/tristan-tyler/Klattschen.git
cd Klattschen
uv sync
```

## Examples

```bash
uv run main.py "we've got a problem over here"
```

> wiːv ɡɑːt ɐ pɹɑːbləm oʊvɚ hɪɹ

```text
W IY V  G AO T  AH  P R AO B L EH M  OW V ER  HH IY R
```

```bash
uv run main.py "Peter Piper picked a peck of pickled pepper. A peck of pickled peppers Peter Piper picked. If Peter Piper picked a peck of pickled peppers, Where's the peck of pickled peppers Peter Piper picked?"
```

> piːɾɚ paɪpɚ pɪkt ɐ pɛk ʌv pɪkəld pɛpɚɹ ɐ pɛk ʌv pɪkəld pɛpɚz piːɾɚ paɪpɚ pɪkt ɪf piːɾɚ paɪpɚ pɪkt ɐ pɛk ʌv pɪkəld pɛpɚz wɛɹz ðə pɛk ʌv pɪkəld pɛpɚz piːɾɚ paɪpɚ pɪkt

```text
P IY T ER  P AE IY P ER  P IY K T  AH  P EH K  AO V  P IY K EH L D  P EH P ER R  AH  P EH K  AO V  P IY K EH L D  P EH P ER Z  P IY T ER  P AE IY P ER  P IY K T  IY F  P IY T ER  P AE IY P ER  P IY K T  AH  P EH K  AO V  P IY K EH L D  P EH P ER Z  W EH R Z  DH EH  P EH K  AO V  P IY K EH L D  P EH P ER Z  P IY T ER  P AE IY P ER  P IY K T
```

