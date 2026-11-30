---
layout: post
title: "Predicting Paths, Preserving Uncertainty"
date: 2026-11-30 12:00:00 -0600
permalink: /blog/soam-spatial-memory-and-uncertainty/
description: "A fast geometric memory passed whole-path accuracy but missed an ambiguity-sensitive test. Neural acquisition was faster still, with larger errors. What this inconclusive spatial-memory screen teaches us about uncertainty, information and fair comparisons."
---

<link rel="stylesheet" href="{{ '/assets/soam-transport.css' | relative_url }}">

<p class="transport-lead">A memory can predict the next several observations reasonably well while getting an important probability wrong. Our latest spatial-memory experiment exposed that distinction—and a limit in how confidently we can interpret it.</p>

A compact geometric model passed our eight-step forecast allowance. It then failed a separate test of an ambiguous future event. A learned encoder was faster, but its forecasts were much worse. The more careful geometric model improved the event estimate at a substantial computation cost. **No method met the complete deployment standard.**

The experiment also raised a question about the test itself. Its reference knows the true room. A learner sees only a finite noisy survey. Before treating their disagreement as an architectural failure, we need to establish how much of that disagreement a public-data learner could avoid.

This is a completed development screen, with a fixed choice made before fresh assessment. The [companion evidence report]({{ '/research/soam-spatial-memory-and-uncertainty/' | relative_url }}) contains the rules, all guards, independent checks and downloads.

## From remembering a pattern to predicting after a movement

The [previous writer study]({{ '/blog/soam-corrective-memory-writing/' | relative_url }}) showed that changing how patterns were written could substantially improve ordinary recall. Ambiguous inputs still produced overconfident choices. The new study asks a related question in a different task: after observing a small environment, can a memory predict what an unfamiliar sequence of movements will reveal while retaining the relevant uncertainty?

The repaired writer was **not** carried into this experiment as a tested component. This is a separate comparison of room acquisition and action-conditioned forecasting, intended to establish competent references for the broader sensorimotor-memory program.

Imagine a small sensor rig moving over a two-channel textured plane. Nine ordered sensor locations sample the field. The agent knows the commanded turns and translations, but the room’s field coefficients and actual motion gains must be inferred. Small unknown motion offsets persist through an episode.

Each room supplies twelve survey excursions from a dock: **76 sensory frames and 64 executed command packets**. The system fits or encodes a persistent room representation, discards the live survey state, and receives two fresh dock readings. It must then predict along eight new eight-step routes without learning from their future observations.

```mermaid
flowchart TD
  A["1 · Observe a supplied survey and executed commands"] --> B["2 · Acquire a persistent room representation"]
  B --> C["3 · Reset live state; receive two fresh readings"]
  C --> D["4 · Read a planned command sequence"]
  D --> E["5 · Forecast whole sensory paths without writes"]
```

This diagram describes the tested pipeline. The geometry, sensor arrangement, motion law, field families, dock and survey policy are supplied. The experiment does not demonstrate learned coordinates, autonomous exploration or navigation control.

## Four ways to acquire the same room

The comparison gave all contenders the same observations and commands.

- **Cheap geometry, E0:** estimate motion gains on small grids, select survey paths, fit the field and retain a compact mixture of room hypotheses.
- **Joint geometry, E+:** initialize from E0, then jointly refine the field and gains while accounting for alternative motion offsets within each survey excursion.
- **Structured encoder, S:** train a recurrent survey encoder on other rooms. It writes eight room hypotheses, which a supplied physical model turns into forecasts.
- **Ordinary recurrent model, R:** train a survey encoder and a recurrent forecast decoder. Both the room encoding and the sensory predictions are learned.

E0 here is a model label in this screen, distinct from the [earlier E0 stationary-memory study]({{ '/research/soam-stationary-memory-and-navigation/' | relative_url }}).

Each neural family had two fixed training seeds. Offline training used 64 rooms and four-step targets; assessment asked for eight steps on fresh rooms. That horizon change is one reason to avoid reading a poor result as a general limit on recurrence or learned acquisition.

<figure class="transport-figure">
  <a href="{{ '/assets/research/soam-transport/forecast-loss.svg' | relative_url }}"><img src="{{ '/assets/research/soam-transport/forecast-loss.svg' | relative_url }}" alt="Mean eight-step kernel loss across 32 fresh rooms: E0 0.0309, E+ 0.0227, structured encoder 0.2730, ordinary recurrent model 0.2710. The true-room oracle averages 0.0233." loading="lazy"></a>
  <figcaption>Lower is better. This score compares whole predicted sensory paths with the observed path; it is not a percentage error. These are descriptive means, not four independent deployment decisions. Neural rows average the two seed-specific statistics within each room. <a href="{{ '/assets/research/soam-transport/room-metrics.csv' | relative_url }}">Room-level data</a>.</figcaption>
</figure>

The learned models had much larger forecast loss. Their training losses were still improving at the cutoff, and every update exceeded the gradient-norm cap before clipping. The fits learned, but the screen did not establish adequate optimization. Longer training, a better-conditioned objective or a different representation might help; none was tested here.

<figure class="transport-figure">
  <a href="{{ '/assets/research/soam-transport/service-cost.svg' | relative_url }}"><img src="{{ '/assets/research/soam-transport/service-cost.svg' | relative_url }}" alt="Mean CPU for acquiring a room and issuing eight forecasts: E0 5.78 milliseconds, E+ 175.45, structured encoder 2.06, ordinary recurrent model 4.81. The horizontal axis is logarithmic." loading="lazy"></a>
  <figcaption>Measured on one machine with one compute thread; the axis is logarithmic. E+ includes its full E0 initialization. Simulator generation and research logging are excluded. The structured encoder’s speed did not compensate for its missing accuracy. Offline bills—2.61 seconds for S and 3.10 for R, including both seeds and common training data—are additional.</figcaption>
</figure>

## The same start can support two different futures

Half the assessment rooms are constructed to make the dock ambiguous: opposite headings produce the same ideal dock readings. The two actual readings are noisy. A forecast must preserve plausible alternatives as it transports them through the commanded actions.

We inspect an observable event: **do the center sensor’s readings at steps 2 and 8 fall on the same side of its initial level?** The initial level is the mean of the two fresh readings in the relevant channel.

This connects two times. A model might predict each time’s distribution adequately and still join them incorrectly into whole futures. For example, a hypothesis chosen for one sampled trajectory should remain the same hypothesis at both times. Pairing observations from different sampled trajectories deliberately breaks that connection and provides a temporal-dependence control.

The reference forecast, or oracle, knows the room’s true parameters. It still has to infer the uncertain launch from the same two readings and account for unknown episode motion offsets. We compare each contender’s event probability with the oracle’s, while also checking the actual observed event and the effect of shuffling time marginals.

The cheap geometric model passed the allowed whole-path loss and the observed-event Brier-score difference. It nevertheless missed the oracle’s conditional event probability by more than the accepted margin.

<figure class="transport-figure">
  <a href="{{ '/assets/research/soam-transport/event-accuracy.svg' | relative_url }}"><img src="{{ '/assets/research/soam-transport/event-accuracy.svg' | relative_url }}" alt="Event-accuracy slack, favorable above zero: E0 mean minus 0.01646 with 95 percent interval minus 0.02856 to minus 0.00436, a precise failure. E+ mean 0.00161 with interval minus 0.01378 to 0.01700, unresolved." loading="lazy"></a>
  <figcaption>Sixteen independent ambiguous rooms, with eight routes averaged within each room. E0’s entire interval is below zero and its halfwidth meets the fixed precision cap. E+ is descriptive: it was not the nominated method, its interval crosses zero, and its halfwidth slightly exceeds the cap. <a href="{{ '/assets/research/soam-transport/decision.json' | relative_url }}">Complete decision table</a>.</figcaption>
</figure>

Two researchers analyzed the same experiment, followed by a fresh judge. The judge independently reconstructed this decisive contrast from **384 archived forecast arrays**, along with the recorded input and outcome bytes. The precise E0 failure survived that check. Agreement among reviewers is not an independent experimental replication.

## A plausible cause, and an important information limit

The field family contains a restricted class and a more flexible class. In the sixteen truly restricted assessment rooms, E0 assigned more probability to the flexible class in **13 rooms**. E+ did so in **3**. A flexible field can introduce an apparent orientation cue where the actual dock is symmetric.

That is a useful diagnostic, not a causal isolation. E+ changes several things at once: survey-path uncertainty, joint gain and map fitting, posterior approximation and computation. The class counts alone cannot tell us which difference mattered.

There is a second possibility. Several true rooms may fit the same finite noisy survey while implying different future-event probabilities. A learner that sees only that survey may be unable to match a reference told which room is real.

**The demonstrated failure is against a more informed oracle.** It is not, by itself, proof of miscalibration against the event frequencies conditional on everything the learner can actually observe. Distinguishing avoidable estimator error from unavoidable information loss is now part of the research question.

## Why the final verdict stayed inconclusive

Eight development rooms selected E0 and fixed its comparisons before 32 assessment rooms were generated. Fresh results could certify that choice, not nominate a different winner. E+ could not take E0’s place after we saw its better event estimate.

The decision also required uncertainty to be small enough. Some positive effects had intervals wholly above zero but wider than the permitted cap. For example, removing the survey greatly worsened E+’s mean forecast loss. The corresponding interval was still too wide for the declared guard. Other oracle-sensitivity intervals crossed zero.

Of the seventeen assertions in the selected certificate, **six passed, one failed precisely and ten were unresolved**. The result gives measured speed and accuracy references, a specific failure worth understanding, and no qualified deployment or training-payback claim.

## What we should establish before the next run

The next step is a mathematical preflight of the ambiguity test. We need an attainable construction or a useful bound for a predictor limited to the public survey, prefix and commands. We also need a realistic joint precision plan based on independent rooms, including native-output storage.

If the standard is attainable and the test can resolve it at feasible cost, a fresh comparison can isolate the suspected survey-path approximation. If those conditions cannot be supported, this workload should not decide the architecture. Increasing training time alone would answer neither question.

The long-term objective remains memory that acquires useful spatial relationships through sensorimotor experience. Persistent loop repair, agreement between independent columns, learned frame transformations and active exploration remain separate, unestablished capabilities. This screen helps define what evidence would make the next architectural decision meaningful.

The [evidence report]({{ '/research/soam-spatial-memory-and-uncertainty/' | relative_url }}) preserves the complete result, including the storage-accounting correction and reproducibility qualifications. Publication uses existing measurements and runs no new learning or forecasting trials.
