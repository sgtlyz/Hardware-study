# 02 · Calibration and Uncertainty

The lab replaces the potentiometer with a pair of removable sensors. The installation changes just when the designer changes the mechanical stop. The two readings differ by four degrees. Friday's report needs to say what changed.

Open [Calibration.pdf](Calibration.pdf). Give yourself about three hours including review. The first four pages use algebra. Page 5 explains variance and includes a short integral. You can use its result directly.

| Pages | Work to keep |
|---|---|
| 1–2 | Two accounts of the same readings, an inspection list and the mistake you most want to avoid |
| 3–4 | The correction you derive, its remaining error and a prediction at an angle you kept out of the fit |
| 5 | A comparison of independent and shared reference errors |
| 6 | A choice of what to repeat and a design for the next trial |
| 7 | An instruction for an assistant and a sentence you would sign |

Download [Review.html](Review.html) and open it locally for page 2. Write your prediction before revealing the independent checks. Try both rules. Save the review before you close the tab. On paper, cover the last column in the first table in [Review.md](Review.md) and do the same comparison.

For page 4, [replay.py](replay.py) prints the competing predictions. From this directory run `python replay.py --angle 70` or choose a different reachable angle between 45° and 73°. No external packages are needed. The third point stays out of the fit.

Finish your own instructions before reading [Brief.md](Brief.md). Then compare your reasoning with [the worked review](Review.md). Its strongest test is a different physical account that reproduces all the readings. A threshold change cannot distinguish two identical records.

[Readings](../Readings.md) · [Next chapter · Signals, Noise and Information](../Chapter03/README.md)
