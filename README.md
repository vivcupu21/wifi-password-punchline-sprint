[![make.fun](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/c/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/vivcupu21/wifi-password-punchline-sprint/rank.svg)](https://make.fun/c/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/vivcupu21/wifi-password-punchline-sprint/reward.svg)](https://make.fun/c/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)

# Wi-Fi Password Punchline Sprint

One line of comedy about Wi-Fi passwords, for the make.fun bounty
[Wi-Fi Password Punchline Sprint](https://make.fun/c/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
($2 pool, 3 paid places).

## The line

> Our Wi-Fi password is taped under the router, so our network is protected by furniture.

## How it works

`main.py` (stdlib only, no network) writes the single-line joke to
`$MAKEFUN_OUTPUT_DIR/entry.txt`. It self-checks the house gate before
writing: UTF-8 text, 1–140 characters, not only whitespace, single line,
no trailing newline (87 bytes).

## Run

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py
cat output/entry.txt
```
