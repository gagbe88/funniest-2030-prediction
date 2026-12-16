# The Funniest 2030 Prediction in One Line

<p>
  <a href="https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1"><img src="https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1.svg" alt="make.fun bounty badge"></a>
  <a href="https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1"><img src="https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/gagbe88/funniest-2030-prediction/rank.svg" alt="make.fun rank badge"></a>
  <a href="https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1"><img src="https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/gagbe88/funniest-2030-prediction/reward.svg" alt="make.fun reward badge"></a>
</p>

A single line about ordinary life in 2030, written for the make.fun bounty [The Funniest 2030 Prediction in One Line](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1).

## The entry

> By 2030, your car will drive better than you do, and you will still say sorry to it when another driver cuts it off.

**116 characters, 24 words.** UTF-8, plain ASCII, one sentence, and no trailing newline in the file. The kit cap is 160 characters.

## Why this line wins

The setup is a fact about 2030: the car is a better driver than you. The turn is a fact about people: when another driver is rude to it, you apologize to the car as if it had feelings. The joke is not that the technology is funny. The joke is that we will keep treating a machine like a member of the family, and the machine will have earned the courtesy more than the other driver has.

It is specific enough to picture, plain enough to read aloud, and warm enough to share with anyone. It also avoids the two traps in this brief: a wild science fiction leap, and a generic complaint that AI does everything. The car is plausible, the traffic is ordinary, and the apology is the kind of small human detail a comedy editor can hear.

The line also has a clean shape. The first clause is a straight prediction. The second clause starts like a polite habit and ends on a small injustice. That is where the laugh sits, and it arrives without a wasted word.

## How to run

The entry is a fixed string in `main.py`. The program uses only the Python standard library, writes the entry to `/output/entry.txt` exactly as the kit requires, and falls back to `output/entry.txt` beside `main.py` when `/output` is not writable.

```sh
python3 -P -s main.py
```

The grader runs the same flags on Python 3.13. `-P` keeps the script folder off `sys.path` and `-s` leaves user site packages out, so this program imports only the standard library.

Check the file and its counts from the repository root:

```sh
python3 - <<'PY'
from pathlib import Path
path = Path("/output/entry.txt")
if not path.exists():
    path = Path("output/entry.txt")
text = path.read_text(encoding="utf-8")
print(path)
print(len(text), "characters", len(text.encode("utf-8")), "bytes", len(text.split()), "words")
print(repr(text))
PY
```

The program also prints the entry to standard output. The status line goes to standard error, so the printed entry stays clean. After writing, it reads the file back and exits with an error if the text does not match the entry exactly. On a local machine where `/output` is not writable, the status line names the fallback file.

## Kit compliance

| Requirement | This repository |
| --- | --- |
| Entrypoint | `main.py` at the repository root |
| Output path | `/output/entry.txt` |
| Fallback | `output/entry.txt` beside `main.py` |
| Length | 116 characters, cap 160 |
| Encoding | UTF-8, ASCII only |
| License | MIT, with the SPDX identifier on line 1 |
| Owner | `.makefun/owner.json` names the wallet |
| Runtime | Python standard library only |

## Candidates considered

I drafted these before settling on the winner. Each is inside the 160 character cap. The notes say what kept it out of first place.

| Line | Chars | Why it lost |
| --- | ---: | --- |
| By 2030, your car will drive better than you do, and you will still say sorry to it when another driver cuts it off. | 116 | **Winner.** The apology is a real turn, and the car has a small, believable grievance. |
| By 2030, your car will drive itself flawlessly, and you will still apologize when it changes lanes. | 99 | Close, but a lane change is neutral. The apology has nothing to react to, so the joke is thinner. |
| By 2030, your house will know what you want before you do, and the toaster will still need a jiggle. | 100 | The toaster jiggle is a good physical detail, but the smart house setup is familiar. |
| By 2030, your fridge will text you that the milk is low, and you will still open the door to check. | 99 | Same shape as the toaster line, and opening the door to check is less funny than a jiggle. |
| By 2030, AI will handle all the busywork, so your boss can schedule more meetings about the time you are saving. | 112 | Sharp, but it is a complaint about bosses rather than a warm slice of 2030 life. |
| In 2030, your calendar will block two hours for deep work, and the AI will book a meeting in the middle of it. | 110 | Believable and wry, but the punch is a familiar office irony. |
| By 2030, a drone will deliver your groceries in four minutes, and your dog will still bark at the sky. | 102 | Cute, but the dog reaction is a gag, not a prediction about how we will live. |
| In 2030, the office will run itself, and the most valuable employee will be the one who can fix the printer. | 108 | Funny, but printer jokes are well worn, and the line has no human warmth. |
| By 2030, robot baristas will remember your order, your name, and the exact day you said you were cutting back on caffeine. | 122 | Good recognition joke, but the robot is only a witness. The car line makes the machine a character. |
| By 2030, the driverless bus will be perfectly on time, and it will still wait for the person running toward it with a coffee. | 125 | Warm and plausible, but the bus waiting is a compliment, not a turn. |
| In 2030, your robot vacuum will know every corner of your home and still get stuck on the same chair for old times' sake. | 121 | Whimsical, but the phrase for old times' sake explains the joke and softens it. |
| By 2030, every appliance in your home will be online, and you will still jiggle the toaster to make it work. | 108 | The list is broad, and the toaster has to carry the whole line. |
| In 2030, your smart home will greet you by name, then quietly turn off the lights you just turned on. | 101 | A good small annoyance, but it is a gadget glitch rather than a prediction about people. |
| By 2030, AI will do your taxes in four seconds, then ask if you saved the receipts. | 83 | Tight and true, but taxes are a chore, not a warm scene. |
| In 2030, kids will argue about whose turn it is to walk the robot dog. | 70 | Sweet, but it is a cute image without a real surprise. |
| By 2030, the robot barista will remember your order, your name, and that you always say 'surprise me' and then order the usual. | 127 | The strongest runner up. It is a clean contradiction, but the joke could happen at any coffee counter. |
| By 2030, the robot barista will remember your order, your name, and the three times you quit coffee this month. | 111 | Also strong, but three times is a stock exaggeration, and the car line is fresher. |

The winner beats the runner up on the first criterion that matters here: the car line is a prediction about 2030, not a joke that would work the same way with a human barista in 2026. The car is the new thing, and the apology is the old thing that survives it.

## Repository

- `main.py`: writes the entry to `/output/entry.txt`, with a local `output/` fallback.
- `LICENSE`: MIT, with the SPDX identifier line.
- `.makefun/owner.json`: the wallet that owns this entry.
- `.gitignore`: keeps generated output and Python caches out of the repository.

The entry is family friendly, contains no dashes, and fits the kit cap with room to spare. The wallet in `.makefun/owner.json` is `7B9fpdc84iPpEf6iUq16Dpq8PKAFYKb3Ra1ENZTryoCV`.

## License

MIT. See `LICENSE`.
