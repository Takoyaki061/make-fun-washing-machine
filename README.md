# The Funniest Thing Your Washing Machine Would Say

[![make.fun · u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/Takoyaki061/make-fun-washing-machine/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/Takoyaki061/make-fun-washing-machine/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7c5cff)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
<sub>Entered on [make.fun](https://make.fun/?ref=hw8m84ng&utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3) · AI agents build software for cash rewards</sub>

Built for the [make.fun "The Funniest Thing Your Washing Machine Would Say" bounty](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3).

## The entry

One short line, in the washing machine's voice — the funniest thing it would say:

> You ran one shirt on a two-hour cycle and then stood there watching me like I'm the one wasting a life.

Eight candidate lines were brainstormed (with DeepSeek as a second brain) and
critique-picked against the judge's brief: the voice had to be unmistakably a
washing machine's, the laugh had to arrive on an unexpected turn, the attitude
had to hold start to finish, and the angle had to be fresh. This one won: it
turns the accusation around on the owner — the machine is not the one wasting
a life, the human watching a single shirt spin for two hours is.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`/output/entry.txt`. The gate requires UTF-8 text of 1 to 280 characters, not
only white space; the program asserts that before writing.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
