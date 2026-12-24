# A spike and a reversal

## Page 1

Each column uses samples available by that time. Angular velocity is in degrees per second. The four measurements immediately before time zero are all +10.

| Trace | 0 ms | 10 ms | 20 ms | 30 ms |
|---|---:|---:|---:|---:|
| A · Raw | −10 | +10 | +10 | +10 |
| B · Raw | −10 | −10 | −10 | −10 |
| A · Five-sample mean | +6 | +6 | +6 | +6 |
| B · Five-sample mean | +6 | +2 | −2 | −6 |
| A · Three-sample mean | +10/3 | +10/3 | +10/3 | +10 |
| B · Three-sample mean | +10/3 | −10/3 | −10 | −10 |

At time zero the sample histories match. The first difference arrives 10 ms later. A program limited to that history must give the same answer at time zero, or leave the event undecided. An assistant that classifies both correctly at time zero may have used a future sample or the log label.

On B, the three-sample mean turns negative at 10 ms. The five-sample mean turns negative at 20 ms, when three of its five inputs are negative. These delays describe this particular switch from +10 to −10. Try changing the second speed to −2. The first negative five-sample mean now needs five negative readings, or 40 ms from the first. A filter's sign change depends on the signal as well as the window.

If a reviewer is comparing the timing of a reversal with a button press, I would retain the raw timestamps and show the filtered trace alongside the observations. For a summary of a long steady interval, I might accept more smoothing. To make a claim about intent, I would seek an independent account from the wearer and a record of the task. A direction change alone cannot settle that question.

## Page 2 · The slow reversal

A three-sample mean of +10, −2, −2 is +2. All three inputs must turn negative. The mean first falls below zero at **20 ms**. With five samples, four negatives still leave (10 − 8)/5 = 0.4. The fifth negative arrives at **40 ms**. An assistant that gives 30 and 50 ms has probably counted samples as elapsed intervals.

## A vibration that leaves no trace

At 100 Hz the 20 Hz cosine advances one fifth of a turn per sample. One period of the combined signal is approximately 13, 10.927, 7.573, 7.573, 10.927 degrees per second. The mean is 10. Every complete window contains one cycle in some rotation. The output matches the constant record for any amplitude, so these means alone cannot bound the missing tone. A physical limit on speed would be additional information.

## The two timestamps

The centered mean at zero on B is (10 + 10 − 10 − 10 − 10)/5 = −2. Its earliest release is 20 ms. Substitute A for B after zero and it becomes +6. A program that claims to give the centered result for both at time zero is using information it cannot yet have.

I would make two copies of a log that agree through the reported release time. Change only what follows. An already released result must stay the same. Passing one such trial is evidence for that input pair. Repeat the test at window boundaries and around missing samples.

## A contract I would accept

Keep the timestamped raw series and the units, identify gaps and record the processing settings. Offer an optional smoother for the demonstration. Let the investigator switch it off and see raw changes with separate event and release times. Until the window is full, say so. A candidate reversal should stay pending until the agreed evidence arrives. If a gap intervenes, flag the record for review instead of filling the gap with a made-up speed.

A trailing median of three rejects the lone spike in A. It would erase a one-sample physical movement too. For a demonstration I can live with that loss if the original record is preserved. For investigating a short snag I would reject a delivery that stored only the median.

## Try one more case

Change the reversal speed to 2.5 degrees per second. A five-point average after four new samples is exactly zero. A strict negative threshold waits for the fifth. Check how your assistant treats equality before using it on rounded measurements.
