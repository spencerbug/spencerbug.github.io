---
layout: page
title: "Spatial Memory and Uncertainty: Evidence and Limits"
permalink: /research/soam-spatial-memory-and-uncertainty/
description: "SOAM-151: continuous-room acquisition, complete-path prediction, ambiguity-event accuracy, deployment costs, frozen decisions and independent verification."
---

<link rel="stylesheet" href="{{ '/assets/soam-transport.css' | relative_url }}">

This report accompanies [Predicting Paths, Preserving Uncertainty]({{ '/blog/soam-spatial-memory-and-uncertainty/' | relative_url }}). It records the November 30, 2026 SOAM-151 development screen. Publication summarizes archived measurements; it adds no fit, forecast, confidence interval or experimental trial.

**Decision: inconclusive for deployment.** Development nominated E0. Fresh assessment precisely failed its oracle-relative event-accuracy gate, with ten other assertions unresolved. No method received a joint deployment or payback certificate. E+ remains a descriptive reference and cannot replace the nominee after assessment. The original experimental allocation is closed.

## Question, observations and supplied structure

The question was whether prior training reduces the total computation for acquiring a new room and serving unfamiliar continuous-path forecasts at the same predictive risk as competent geometric fits. The wider research goal concerns acquired sensorimotor memory. This screen supplies the rigid planar action law, calibrated sensor rig, dock, coordinate conventions, two polynomial field families and survey policy.

A sensory frame contains two channels at nine ordered ports: a center and eight points on a ring. A room has field coefficients and two motion gains; each survey excursion or cold launch has independent persistent travel/turn offsets. Each public survey contains twelve docked excursions, 76 frames and 64 executed packets. Eight excursions turn then advance; four use small elbow paths. No achieved odometry, true pose, class, gains or future observations enter the contender's cold interface.

Half the rooms have a restricted field whose ideal dock observations are identical under opposite headings. The other half use the fuller field family. The actual class is hidden from contenders. Each of four paired cold plans shares one actual start, two noisy prefix readings and motion offsets. Their first two travel/turn pairs are reversed; their final four command packets match. Actual future sensor noise is distinct between the pair. A method issues 24 complete eight-step sensory paths per query after resetting live state. Persistent banks and priors must remain unchanged.

The oracle knows the true room coefficients and gains. Its launch and episode offsets remain uncertain, and its launch update uses the same observed prefix. It has more information than a finite-survey learner. An error against that oracle is not automatically observed-frequency miscalibration under the learner's information.

## Methods and workload

<div class="transport-scroll" tabindex="0" role="region" aria-label="Method definitions and room memory" markdown="1">

| Method | New-room acquisition | Cold reader | Persistent numerical room state |
| --- | --- | --- | ---: |
| E0 | Gain grids, selected survey paths, conditional field fits | Supplied physical mixture | 64 atoms; 8,192 bytes |
| E+ | E0 initializer plus joint bounded likelihood refinement | Supplied physical mixture | 64 atoms; 8,192 bytes |
| S | Learned 32-unit recurrent survey encoder | Supplied physical mixture | Eight slots; 1,024 bytes |
| R | Learned 32-unit recurrent survey encoder | Learned 32-unit recurrent decoder | Eight slots; 480 bytes |

</div>

These state sizes exclude diagnostics, serialization and shared prior weights. Both neural seeds remain stored: each S prior has 9,336 FP32 parameters and each R prior has 20,756. S's decoder uses the supplied field and motion laws; R's decoder predicts its own sensory means and noise scales without teacher forcing future observations. The reported service policy chooses a fair one of the two fixed priors per room; statistics are averaged across those seeds within room. The seeds are not extra independent rooms.

Each production prior received 256 Adam updates, batch size eight, on 64 training rooms with four-step future targets. The 8,192 production route presentations reuse those observations. Profile priors use only the two profile rooms and never serve production.

<div class="transport-scroll" tabindex="0" role="region" aria-label="Complete execution inventory" markdown="1">

| Phase | Rooms | Prior fits | Explicit fits | Encodings | Updates | Cold issues |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Profile | 2 | 4 | 4 | 8 | 8 | 184 |
| Offline | 64 | 4 | 0 | 0 | 1,024 | 0 |
| Development | 8 | 0 | 16 | 32 | 0 | 704 |
| Assessment | 32 | 0 | 64 | 128 | 0 | 2,816 |
| **Total** | **106** | **8** | **84** | **168** | **1,032** | **3,704** |

</div>

The 3,704 issues include eight profile replays and yield 88,896 sampled eight-step paths. No phase failed; no room, arm or failed attempt was excluded or replaced. All phases ran once. The profile's invariant and 1.5-fold remaining-resource checks passed before production.

## Scoring and frozen selection

The complete-path loss is a normalized kernel score using the equally weighted Gaussian bandwidths .08 and .30. Distances are mean squared distances over the selected sensory coordinates. The score includes an off-diagonal ensemble term; it is not normalized RMSE or a percent error. Separate scores cover the first step, all eight steps and the common suffix. Order preference compares the own-plan and opposite-plan suffix predictions against the same realized suffix. Positive preference favors the correct command order.

The binary event asks whether center channel-two readings at steps 2 and 8 are on the same side of the mean of the two prefix readings. For each model, *q* is the event probability estimated from intact trajectories and *r* pairs the model's two time marginals independently. The oracle supplies *p = qₒ* and *rₒ*. Define:

$$
V=E[(p-r_O)^2],\qquad C_m=E[(q_m-p)^2],
$$

$$
T_m=E[(r_m-p)^2-(q_m-p)^2],
$$

$$
S_m=\tfrac12 V-E[((q_m-r_m)-(p-r_O))^2].
$$

For a contender, the event-accuracy slack is one half of V minus C; the useful-pairing slack is T minus one quarter of V; S checks the signed dependence correction. Favorable slacks are strictly positive. A model must also pass an observed-outcome Brier allowance. Each probability is estimated separately in the first and second halves of twelve trajectories. Products across halves estimate squares without treating probability-estimation noise as extra room replication. The shuffled probability uses all 132 ordered distinct-index pairs within each half.

The common method requirements were:

<div class="transport-scroll" tabindex="0" role="region" aria-label="Common risk requirements" markdown="1">

| Requirement | Favorable slack | Maximum 95% halfwidth |
| --- | --- | ---: |
| Eight-step risk | .02 minus oracle-relative loss excess | .020 |
| First-step risk | .02 minus oracle-relative loss excess | .020 |
| Common-suffix risk | .02 minus oracle-relative loss excess | .020 |
| Correct order | Own-plan order preference | .015 |
| Observed event | .04 minus oracle-relative Brier excess | .040 |
| Event-probability accuracy | .5V − C | .015 |
| Useful own pairing | T − .25V | .020 |
| Signed dependence | S | .015 |

</div>

Event requirements use the sixteen ambiguous rooms. Other risk and cost contrasts average the two strata equally. Ordinary 95% paired room intervals use a stratified Welch calculation, or fifteen degrees of freedom for the alias-only contrasts. Every contributing stratum must have positive variance. Width caps are inclusive; scientific inequalities are strict. An interval on the correct side but too wide remains unresolved. Displayed marginal intervals across all comparisons do not have simultaneous coverage.

Eight development rooms selected **E0 as nominee and geometric anchor**. Its preselected rival proofs were cost against E+, cost against R, and exclusion of S on common-suffix risk. The 17 distinct assessment assertions comprise eight method requirements, five global guards and four assertions across those three rival proofs. The development nomination was sealed before generating assessment rooms. No retrospective replacement or alternative exclusion was allowed.

## Fresh assessment and controls

Means below use 32 fresh rooms, except Brier uses sixteen ambiguous rooms. Neural means average seed-specific statistics within room. Lower loss is better. CPU is acquisition plus eight complete forecast calls.

<div class="transport-scroll" tabindex="0" role="region" aria-label="Assessment means and mandatory controls" markdown="1">

| Method / control | First step | Eight steps | Common suffix | Alias Brier | Service ms |
| --- | ---: | ---: | ---: | ---: | ---: |
| True-room oracle | 0.00168 | 0.02332 | 0.03270 | 0.19792 | — |
| E0 | 0.00208 | 0.03089 | 0.04472 | 0.20079 | 5.78 |
| E+ | 0.00163 | 0.02274 | 0.03239 | 0.20383 | 175.45 |
| Structured S | 0.16430 | 0.27297 | 0.32835 | 0.49693 | 2.06 |
| Ordinary R | 0.17416 | 0.27101 | 0.30620 | 0.31985 | 4.81 |
| Survey replaced by prior | 0.31448 | 0.40331 | 0.44141 | 0.43224 | — |
| E+ plan hidden | 0.04881 | 0.16666 | 0.20782 | 0.24859 | — |
| E+ gains clamped | 0.00170 | 0.02400 | 0.03455 | 0.19602 | — |
| S1 gains clamped | 0.17234 | 0.28565 | 0.34270 | 0.45242 | — |

</div>

E+'s empirical kernel score slightly below the oracle is compatible with finite particle and outcome variability; it does not establish better expected prediction than a correctly integrated oracle. S passed its descriptive order test. R precisely failed its first-step risk allowance. E+ descriptively passed six method requirements, but its event-error and order-precision requirements remained unresolved. Its secondary status is preserved.

<div class="transport-scroll" tabindex="0" role="region" aria-label="All assertions in the locked deployment certificate" markdown="1">

| Locked assertion | Mean slack | 95% interval | Halfwidth / cap | Result |
| --- | ---: | --- | --- | --- |
| Cost / Eplus/arithmetic | 1.86810 | [1.69255, 2.04365] | 0.17555 / 0.200 | pass |
| Cost / Eplus/log | 3.37506 | [3.28897, 3.46114] | 0.08608 / 0.250 | pass |
| Cost / R/log | 0.50879 | [0.49236, 0.52522] | 0.01643 / 0.250 | pass |
| E0 / event direction | 0.00155 | [-0.00242, 0.00552] | 0.00397 / 0.015 | inconclusive |
| E0 / event error | -0.01646 | [-0.02856, -0.00436] | 0.01210 / 0.015 | fail |
| E0 / event pairing | -0.00002 | [-0.00414, 0.00410] | 0.00412 / 0.020 | inconclusive |
| E0 / event risk | 0.03712 | [0.00014, 0.07411] | 0.03699 / 0.040 | pass |
| E0 / order | 0.10179 | [0.07867, 0.12491] | 0.02312 / 0.015 | inconclusive |
| E0 / risk1 | 0.01960 | [0.01923, 0.01998] | 0.00037 / 0.020 | pass |
| E0 / risk8 | 0.01242 | [0.00042, 0.02442] | 0.01200 / 0.020 | pass |
| E0 / risk suffix | 0.00798 | [-0.00695, 0.02292] | 0.01493 / 0.020 | inconclusive |
| Exclude / S/risk suffix | -0.27565 | [-0.31465, -0.23665] | 0.03900 / 0.020 | inconclusive |
| Global / history | 0.38057 | [0.32787, 0.43326] | 0.05270 / 0.020 | inconclusive |
| Global / oracle observed | 0.01184 | [-0.00930, 0.03298] | 0.02114 / 0.040 | inconclusive |
| Global / oracle order | 0.10093 | [0.07744, 0.12442] | 0.02349 / 0.015 | inconclusive |
| Global / oracle variance | 0.01232 | [-0.00441, 0.02905] | 0.01673 / 0.040 | inconclusive |
| Global / plan | 0.14392 | [0.12233, 0.16550] | 0.02158 / 0.020 | inconclusive |

</div>

There were **six passes, one precise failure and ten unresolved assertions**. E0's event-accuracy slack was −.01646, 95% interval [−.02856, −.00436], halfwidth .01210 within .015. Its mean squared oracle-event discrepancy C was .02512 against an allowance .5V of .00866. The mean V itself was .01732. E+'s descriptive C was .00705. The observed-event Brier allowance and the oracle-relative probability criterion assess different properties; E0 passed the former.

All five common controls were unresolved under the full rules. Two oracle-sensitivity intervals crossed zero. Positive oracle-order, history-removal and plan-removal effects exceeded their allowed halfwidths. E0's preselected S exclusion also had a wholly negative interval that was too wide. These outcomes were not converted into passes or precise negatives after inspection.

## Timing, training and explanatory limits

Service CPU includes preprocessing, new-room acquisition and all eight cold issues. Standalone E+ includes its E0 initializer. Simulator generation, scoring, audit hashing and measured callback logging are research overhead, excluded from deployment service. E0 and E+ form one timing block in dependency order; neural acquisition and cold issue order were randomized. Single-machine timing and cache effects limit generalization.

A neural nominee compared with geometry, or S compared with R, would need strictly better than twofold savings in both mean-log and arithmetic service CPU. Geometry versus neural tests whether the required twofold neural mean-log saving is absent. E0's favorable mean-log slack against R was .50879, 95% interval [.49236, .52522]. R is somewhat faster in raw milliseconds but misses that prescribed hurdle.

Both seed fits and prior serialization, plus common training data once per standalone family, cost **2.6124 CPU seconds for S and 3.1043 for R**. A payback claim additionally needs ordinary mean seconds saved with a positive 99% lower bound and a precision cap. The E0–E+ saving interval [.14820, .19115] seconds had halfwidth .02147 above its .01817 cap. No finite qualified payback was reported. A point-estimate division would not repair the failed common-risk certificate.

Every one of the 256 production updates in each neural fit exceeded the norm-1 gradient cap before clipping. Repeated-cycle training loss kept improving through epoch 32. These are finite, successful updates, not evidence of adequate convergence. The noise models differ between S and R, so raw training likelihood magnitudes are not directly comparable. Optimization, mixture size, objective conditioning and four-step versus eight-step training remain confounded.

B's post-run diagnostic found that E0 favored the full field family in 13/16 truly restricted assessment rooms; E+ did so in 3/16. Both favored it in 16/16 full rooms. This uses hidden class labels only for a disclosed retrospective analysis. It suggests a path/class inference explanation but does not isolate the cause of the event-probability miss. In E+, fourteen of 128 fresh refinement starts reached their iteration cap. More exhaustive inference was not demonstrated.

## Independent checks, custody and resources

Two researchers locked their reports before a fresh judge inspected them together. The judge's separate verifier reconstructed the event contrast from 384 original native forecast arrays, inert input/outcome bytes and sixteen independent room averages. It also reconstructed service CPU from individual issue records and checked all four training traces. This agreed with the decisive interval. Review agreement is not replication.

Native forecast arrays were sealed before scoring: FP64 for physical/S readers, FP32 for R. All eight named replay arrays were byte-identical. Public input, bank and relevant model fingerprints were unchanged across reads. Reconciliation verified all 4,502 declared outputs. The full exposure totals were 14,488 delivered frames, 13,640 distinct arrays and 11,520 executed packets; replay and training presentations were separately counted.

The four execution phases charged 93.937836 CPU seconds and 77.812623 summed wall seconds including supervision and conservative sealing reservations. Independent reconciliation, judge verification and final accounting bring metered totals to **95.423458 CPU seconds and 79.433205 summed wall seconds**. Peak recorded process-tree/reaped RSS was 355,680,256 bytes. Static authoring and report inspection were unmetered; .5-second RSS polling cannot rule out shorter spikes. These figures describe research execution and audit, not the later work of producing this publication.

The original artifact polls omitted historical documents copied into sparse reviewer worktrees and their Git indices. The preserved original assessment charge was 106,440,875 bytes. Corrected closure accounting measures 117,456,509 bytes; adding a 1 MiB sealing reserve gives **118,505,085 bytes (113.02 MiB)**, under the 128 MiB ceiling. It includes whole checkouts, shared worktree metadata, new Git objects and the single canonical data archive. The correction changes accounting, not scientific observations.

Generating source commit was `8d8156a59c6d18564f12573b9d241723a6c1d8b8`. The closure commit was `49ab305`. Python 3.12.13, NumPy 2.5.4 and PyTorch 2.14.1 ran on macOS arm64 with one compute and interop thread, deterministic Torch operations, namespace 149 and prior labels 1/2. No GPU or Qwen was used. The inherited contract named counter-based streams; implementation hashes phase/room/channel into per-issue streams and consumes fixed vectors sequentially. It does not give each particle an independent addressable counter. Fixed physical layouts, separate R/hidden-plan streams and exact replay support this execution; changing vectorization needs a new audit.

## Evidence downloads and next decision

- [Summary and plotted estimates (JSON)]({{ '/assets/research/soam-transport/summary.json' | relative_url }})
- [Per-room assessment means and costs (CSV)]({{ '/assets/research/soam-transport/room-metrics.csv' | relative_url }})
- [Complete frozen assessment decision and intervals (JSON)]({{ '/assets/research/soam-transport/decision.json' | relative_url }})
- [Source identities and evidence digests (JSON)]({{ '/assets/research/soam-transport/source-manifest.json' | relative_url }})
- [Figure renderer](https://github.com/spencerbug/spencerbug.github.io/blob/master/scripts/render_soam_transport.py) · [Forecast plot PNG]({{ '/assets/research/soam-transport/forecast-loss.png' | relative_url }}) · [Cost plot PNG]({{ '/assets/research/soam-transport/service-cost.png' | relative_url }}) · [Event plot PNG]({{ '/assets/research/soam-transport/event-accuracy.png' | relative_url }})

These downloads expose the estimates used here and their provenance. They do not constitute the full native-array archive, fitted priors or a complete runnable study release; those remain in the local research repository. The original frozen protocols and negative outcomes were not revised for publication.

The judge recommends a **paper-only public-information and precision preflight**. Establish an attainable forecast or a quantitative obstruction for the same finite public information; distinguish removable path/class error from irreducible survey uncertainty; and estimate a feasible joint assessment under a range of room variances and event signals. Every SOAM-151 room is now exposed. Any changed design requires a new version and fresh evaluation. No additional model run is selected by this publication.
