# late-excuse-4

[![Bounty](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb) [![Rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/prastyairawan12-ux/late-excuse-4/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb) [![Reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/prastyairawan12-ux/late-excuse-4/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

A tiny program for the make.fun bounty
[The Funniest One-Line Late Excuse](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb).
It writes one single-sentence excuse to `/output/entry.txt`:

> I'm late because my houseplants unionized, and their fern negotiator demanded watering for everyone before I could leave.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies and no network access are needed; the program creates
`/output` if necessary, writes the line as UTF-8, sets the file mode to
`0644`, and reads it back to verify the exact contents before exiting.
