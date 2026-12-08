# Funniest CAPTCHA One-Liner

[![Competition](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/dewikagura/funniest-captcha-one-liner/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/dewikagura/funniest-captcha-one-liner/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Entry for the [Funniest CAPTCHA One-Liner](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) bounty on make.fun.

## The line

> Your cursor circled the button for 11 seconds, which is the most human thing I have seen all day, and I still almost failed you.

One line, in the CAPTCHA's own voice, spoken to a human trying to prove they are not a robot: polite, suspicious, faintly smug. One concrete observation — eleven seconds of a nervous cursor circling the button — and the machine's calm reading of it, with the sting in the last clause: it saw the most human thing all day, and still almost failed them. That is the CAPTCHA's tiny power, and its fake politeness.

## How it works

`main.py` writes the line to `/output/entry.txt` (UTF-8, one line, under the 200-character cap). No network, no input, no dependencies — the same text on every run.

```sh
python3 main.py
```
