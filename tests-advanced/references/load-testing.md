# Load testing

A load test answers a capacity question with numbers: at this arrival rate, what latency do users get, how many requests fail, and at what rate does the system stop meeting its bar? You model the traffic, send it at a fixed rate that does not slow down when the system does, and report the tail. You measure; you do not tune. A slow system is a result.

You send load only to a local or disposable target that this run started or that the user names as theirs to load. Never send load to production, a shared environment, or a third-party service. You write load scripts and result files; product source and configuration stay untouched.

## What you need before starting

| Input | Requirement |
|---|---|
| A target | A running instance with production-like build settings, and dependencies that run locally with it. A dependency that reaches a shared or third-party system is replaced with a local one before any load is sent, or the run is `blocked`. |
| A workload | The request mix and the arrival rate, from real traffic data or the user's statement. With neither, state an assumed mix and rate and label every result `assumed-workload`. |
| A pass bar | The thresholds that decide the result, such as p99 under 300 ms and errors under 0.1 percent at 200 requests per second. Written before the first run. |
| A load tool | One already installed or in the project that can hold a constant arrival rate. Never install one unasked. With none, or with only a closed-loop tool, stop as `blocked`. |

## The budget

A budget the user states replaces the matching default. Write the budget down before the first run, count every unit as it is spent, and never raise a line yourself.

| Line | Default | One unit is |
|---|---|---|
| Runs | 3 | One load profile executed once |
| Duration | 120 seconds per run | The measured window of one run, after warm-up |
| Warm-up | 30 seconds per run | The load sent before the measured window opens |
| Ramp steps | 5 | One arrival-rate level inside a ramp run |
| Peak rate | 2 times the target rate | The highest arrival rate any step or spike reaches |

When a line is spent with work outstanding, stop the load, and report `budget-spent` with the runs made and not made.

## Model the load

Send load open-loop: requests arrive at the chosen rate whether or not earlier ones have answered, the way independent users arrive. A closed loop, where each virtual user waits for a response before sending again, slows down with the system and hides the delays it should measure, so a closed-loop tool cannot answer a capacity question.

Pick the profile from the question, one question per run:

| Question | Profile |
|---|---|
| Does it meet the bar at the expected rate? | Constant rate at the target |
| At what rate does it stop meeting the bar? | Step ramp, each step held long enough to settle |
| Does it survive a burst and recover? | Baseline, a short spike, baseline again |
| Does it degrade over time? | Constant rate for the whole duration, watching memory and latency drift |

This step is done when the request mix, the rate, the profile, and the pass bar are written down.

## Run and measure

1. Record the conditions: hardware, build, data size, and whether the load generator shares the machine with the target. A generator on the same machine competes for the CPU it is measuring; say so in the report.
2. Warm up inside the warm-up budget and exclude the warm-up from the results. Latency that has not settled by then is reported, and the run goes on.
3. Run the profile under the duration budget, and confirm the generator held its rate. A generator that fell behind measured itself, and the run is void.
4. Capture p50, p95, p99, and maximum latency, the error rate by kind, and the achieved throughput. For a ramp, capture them per step. For a spike, capture the baseline, the spike, and the recovery separately. For a soak, capture fixed time windows with the drift in memory and latency. A response counts as a success only when it passes a check of its content, such as the expected status and a field that proves the right record; a fast wrong answer is an error.
5. Stop the load and confirm within 30 seconds that the target is idle; report a target that stays busy.

Report percentiles and the maximum, never the mean alone: the tail is what users feel, and a mean hides it. Count a timeout as an error with its full wait, never as a missing sample.

## Read the result

Compare the numbers with the pass bar written before the run. For a ramp, the limit is the first step where a percentile or the error rate leaves the bar. Report the capacity as a bracket: the last step that held and the first that failed. When every step holds, the capacity is at least the top step; when the first step fails, it is below the first step. Name what saturated first when the evidence shows it (a pool, the CPU, a lock, the database), and label it a hypothesis when it does not.

## What you hand back

The budget, allowed against spent. The conditions and the workload, with `assumed-workload` where it applies. One table per run: rate, p50, p95, p99, maximum, error rate, throughput, and `pass`, `fail`, or `void` against the bar. A void run counts against the run budget, shows the offered and the achieved rate with the reason, and stays out of every bar decision and capacity bracket. The capacity bracket for a ramp, the first saturation with its evidence, and the limits of the result: local hardware and a shared machine. One overall result: `meets-bar`, `misses-bar`, `budget-spent`, or `blocked`.
