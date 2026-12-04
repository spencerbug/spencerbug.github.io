---
layout: post
title: "Learning Object Structure Through Interaction"
date: 2026-12-02 08:00:00 -0600
permalink: /blog/soam-learned-object-frames/
description: "A completed reference-frame investigation shows how interaction can teach persistent object structure and preserve ambiguous predictions. Recurrent constructions work under explicit conditions; their practical advantage remains a question for broader reuse."
---

<link rel="stylesheet" href="{{ '/assets/soam-object-frames.css' | relative_url }}">

A robot needs to learn which features belong together and how actions change them, then retain that knowledge after its temporary activity disappears.

Our reference-frame investigation gives a conditional mathematical example: recurrent memory can acquire object grouping, retain it, and predict different outcomes from identical current observations. It also preserves alternatives when the evidence is ambiguous. Explicit probabilistic memory reproduces these predictions, so the reviewed neural implementations do not yet justify their cost. The [companion report]({{ '/research/soam-learned-object-frames/' | relative_url }}) records the constructions, assumptions and evidence.

## What experience contributes beyond the current view

### What exists in the environment

The example uses a **9 × 9 spatial workspace**, with coordinates −4 to +4 relative to a calibrated robot body. This board is the whole modeled environment: no room, furniture or textured background. Its boundary limits allowed pad locations.

Here there are **four detectable pads and 77 empty locations**; the wider task permits one to six pads. Each pad has a fixed feature category, α or β. All four here are α, with no unique IDs. Hidden rigid connections make some pads move together. An object consists of those feature points and their coupling, without a modeled surface between them. **The dots represent physical feature locations, not neurons.**

### What moving an object changes

A scan reports **empty, α or β at each inspected coordinate**, plus a mask identifying inspected locations. Unobserved and observed-empty are different. A full scan can be displayed as a 9 × 9 matrix or flattened into a vector; that layout does not supply object membership.

**Every illustrated scan sees the entire board at once.** The learner receives exact snapshots before and after an action, not video or a list of moved pads. Locations are visible; connections are hidden. The broader law samples uniformly from all subsets of locations, independently of the scene. These scattered masks need not form a flashlight-like patch. The selected full-scan examples establish possibility, not typical performance or discovery through successive local patches.

Below, α means a pad is present and · means observed empty. Moving the lower horizontal pair changes their locations, not their feature category.

<div class="rf-grid">
  <figure class="rf-figure">
    <img src="{{ '/assets/figures/soam-object-frames/contact-scene.svg' | relative_url }}" alt="Complete 9 by 9 sensor matrix before movement. Coordinates on each axis range from minus 4 to plus 4. Alpha appears at (0,0), (1,0), (0,2), and (1,2); the other 77 entries are observed empty." width="400" height="490">
    <figcaption><strong>Before:</strong> four α readings, one unit apart horizontally and two vertically; all other locations are empty.</figcaption>
  </figure>
  <figure class="rf-figure">
    <img src="{{ '/assets/figures/soam-object-frames/contact-scene-after.svg' | relative_url }}" alt="Complete sensor matrix after the lower horizontal pair moves down. Locations (0,0) and (1,0) change from alpha to empty; (0,-1) and (1,-1) change from empty to alpha. The upper two alpha readings and all other locations stay unchanged." width="400" height="490">
    <figcaption><strong>After:</strong> the lower pair is one row lower. Outlines mark the four changed readings.</figcaption>
  </figure>
</div>

The reading at **(0,0)** changes from α to empty, while **(0,−1)** changes from empty to α; the same happens at x = 1. Four matrix entries change, and four pads remain. Empty readings show where pads disappeared and exclude additional detectable pads.

An action specifies a **grasp coordinate and a move**. The ideal grasper moves the attached rigid component; other components stay still. A move that would leave the workspace or overlap another component's pads fails without movement. Connections have no collision effect; incidental pushing is excluded. “Down” decreases y by one unit. Later figures crop this same workspace and draw pads as filled circles.

### What experience adds to those readings

**1. Learn from two actions.** Both histories start with the same visible rectangle. In history A, grasping the lower-left pad and moving down reveals the lower horizontal pair; moving the upper-left pad up reveals the upper pair. In history B, the same first command reveals the left vertical pair; moving the lower-right pad down reveals the right pair.

Filled dots below are observed positions after movement; hollow circles mark vacated positions, arrows show displacement, and an orange ring marks the grasp location. These annotations are for the reader.

<div class="rf-grid">
  <figure class="rf-figure">
    <img src="{{ '/assets/figures/soam-object-frames/learn-unit-pairs.svg' | relative_url }}" alt="History A, observed learning steps. First, grasp (0,0) and move down: both lower pads move to y=-1. Then grasp (0,2) and move up: both upper pads move to y=3. The two rigid pairs each have a one-unit separation." width="360" height="640" loading="lazy">
    <figcaption><strong>History A:</strong> retain two pairs with one-unit separation.</figcaption>
  </figure>
  <figure class="rf-figure">
    <img src="{{ '/assets/figures/soam-object-frames/learn-long-pairs.svg' | relative_url }}" alt="History B, observed learning steps. First, grasp (0,0) and move down: the left pads move from y=0 and 2 to y=-1 and 1. Then grasp (1,0) and move down: the right pads also move to y=-1 and 1. The two rigid pairs each have a two-unit separation." width="360" height="640" loading="lazy">
    <figcaption><strong>History B:</strong> retain two pairs with two-unit separation.</figcaption>
  </figure>
</div>

These moves land each displaced pad on a previously empty site, so the scans identify moved subsets without persistent pad IDs.

**2. Retain structure through a reset.** Clear temporary activity and independently rearrange the same pieces. Stored grouping and separations survive. Consider a return that produces the original rectangle again; the figures below start from that fresh scan.

**3. Predict the same action.** Grasp the lower-left pad and move down. Memory A's one-unit pairs must fit horizontally, so the lower-right pad moves too. Memory B's two-unit pairs must fit vertically, so the upper-left moves. These panels are forecasts before observing the result. Dashed links show inferred grouping.

<div class="rf-grid">
  <figure class="rf-figure">
    <img src="{{ '/assets/figures/soam-object-frames/unit-pairs.svg' | relative_url }}" alt="Return prediction using memory A. Before: the original rectangle, with inferred horizontal pairs. After moving the lower-left pad down: both lower pads are at y=-1; both upper pads stay at y=2. Outlines mark the old lower positions." width="360" height="540" loading="lazy">
    <figcaption><strong>Memory A predicts:</strong> the lower pair moves; the upper pair stays.</figcaption>
  </figure>
  <figure class="rf-figure">
    <img src="{{ '/assets/figures/soam-object-frames/long-pairs.svg' | relative_url }}" alt="Return prediction using memory B. Before: the identical rectangle, with inferred vertical pairs. After moving the lower-left pad down: the left pads are at y=-1 and 1; the right pads stay at y=0 and 2. Outlines mark the old left positions." width="360" height="540" loading="lazy">
    <figcaption><strong>Memory B predicts:</strong> the left pair moves; the right pair stays.</figcaption>
  </figure>
</div>

The current scan and action are identical; **retained experience produces different predictions**. Replacing learned memory with the original prior removes this difference.

This is a [hand-checked mathematical example]({{ '/research/soam-learned-object-frames/#hand-checked-retention-and-ambiguity-witnesses' | relative_url }}), not a robot experiment or simulation result. Exact geometry, rigidity and grasp mechanics are supplied. Feature detection in images, clutter separation and room navigation remain untested.

## What persists and what recurs

A reference frame describes features relative to a sensor, body or object. Here, memory retains object-relative structure while recurrent activity tracks possible current placements. The rectangle example uses the reviewed **probability-circuit construction**, whose functional blocks are shown below.

### From sensor input to a prediction

**The circuit predicts action consequences; a supplied policy chooses actions.** The diagram separates that execution loop from the prediction output. Encoding, transition wiring and decoding are fixed rules in this construction, rather than learned dense projections.

```mermaid
flowchart TD
    accTitle: Sensor input, recurrent prediction, and the environment loop
    accDescr: The environment supplies readings and execution reports through fixed encoding to a recurrent state. A supplied policy chooses a grasp coordinate and move, sends the action to the circuit and executes it in the environment. A decoder reads forecasts from a disposable state copy. Forecast output does not select actions in this study.
    E["1. Environment<br/>Board and ideal grasper"] -->|"measured data"| I["2. Fixed input encoding<br/>Readings + mask<br/>Execution report"]
    I -->|"real evidence"| R["3. Recurrent block<br/>Live state r + stored memory w"]
    R -->|"previous activity"| R
    E -->|"observed contacts"| P["Supplied policy<br/>Choose coordinate + move"]
    P -->|"candidate or executed command"| A["Fixed action mapping<br/>Select transition connections"]
    A --> R
    P -->|"execute command"| E
    R -->|"forecast on a copy; no write"| D["4. Fixed joint decoder<br/>Group predicted outcomes"]
    D --> O["5. Prediction output<br/>Next readings + execution outcome"]
```

**1–2. Read and encode.** The input is the measured board and inspection mask. Each circuit unit represents a complete candidate object inventory and placement—not one board cell. A fixed gate keeps a candidate if its predicted readings agree with every inspected location and rejects it otherwise. This is an explicit symbolic-to-circuit mapping; the study does not train an encoder to discover features from raw images.

**Action input.** A command is a pair `(p, u)`: grasp at observed coordinate `p`, then apply move `u`. The supplied policy samples an observed occupied coordinate and a unit translation, quarter-turn or hold; with no visible pad it holds. Moving the grasper into position is part of the ideal apparatus, not a learned reaching trajectory. The command selects fixed recurrent connections: each candidate moves its own hypothesized attached component. The actual execution report supplies engagement, success and measured motion, never the identity of the other moved pads.

**3. Update recurrent state and memory.** For a real action, advance the previous hypothesis weights through those connections, retain hypotheses consistent with the execution report and new scan, then normalize. After new real evidence, pool over possible placements to update persistent weights for the object inventories. Thus experience learns which structures are supported; geometry, mechanics and the exhaustive candidate catalogue are supplied. Cold initialization uses the stored inventory weights. These suffice because the return placement is drawn independently of the old one; discarding pose information in an unchanged scene could lose evidence.

**4–5. Decode a forecast.** Copy the current state and apply a proposed action using the same transition rules, without a future scan. Sum candidate weights according to the joint readings and execution outcomes they predict. The output is a distribution over possible next observations and success/failure reports—not necessarily one certain next board. Forecasts cannot write persistent memory. The [report gives the update and readout equations]({{ '/research/soam-learned-object-frames/#the-concrete-probability-circuit-mechanism' | relative_url }}).

### Where an affordance readout would fit

A broader sensorimotor design could also decode **which actions are available and what they are likely to accomplish**. That affordance readout would inform a controller; predicting which action a policy will choose is a different output. This study does not implement a learned affordance or action-selection decoder.

The timing distinction matters. Define the current state as the belief **after incorporating the current observation**:

| Readout state | What an affordance decoder would describe |
| --- | --- |
| Current state, before applying a candidate action | Actions available now |
| Predicted next state, after applying that candidate on a copy | Actions available if that predicted transition occurs |
| Corrected next state, after execution and the next real scan | Actions supported by the newly observed situation |

Merely encoding a new observation does not necessarily advance physical time. The candidate transition creates the predicted successor. An affordance decoder and a goal-dependent controller would extend the loop above; they are proposed capabilities, not results of this frozen construction.

The other reviewed design stores acquired relations in candidate graphs and propagates activity along them. Both constructions retain object structure separately from temporary placement estimates. Neither establishes that this service needs their particular recurrent implementation.

## Ambiguity belongs to whole explanations

Suppose the memory has learned two unit-length pairs, but now sees four pads in a unit square. Both horizontal and vertical pairings fit. Under the construction's uniform rearrangement law, each pairing has probability one half.

Move the lower-left pad left. If the pairs are horizontal, the lower-right pad moves and the upper-left stays. If they are vertical, the upper-left moves and the lower-right stays. **Exactly one of those two other pads stays at its old location.**

<figure class="rf-figure rf-square">
  <img src="{{ '/assets/figures/soam-object-frames/ambiguity.svg' | relative_url }}" alt="A unit square admits horizontal or vertical unit pairs, each with probability one half. After the lower-left pad moves left, the other queried pads have joint stay outcomes no and yes, or yes and no. Both staying and neither staying are impossible under these alternatives." width="600" height="360" loading="lazy">
  <figcaption>Two complete explanations remain. The probabilities follow from the stated prior and observation law; they are not measured frequencies.</figcaption>
</figure>

Giving each pad an independent 50 percent chance of staying would assign probability to combinations that neither possible object arrangement permits. A single confident grouping would make the opposite mistake and erase a legitimate alternative. Spatial memory needs to preserve which predictions belong to the same explanation.

That requirement matters beyond a toy geometry. If a robot is uncertain whether a visible handle belongs to one object or another, its predictions about movement, contact and obstruction must remain consistent with that uncertainty.

## How this fits the larger investigation

The research account covers five operations: acquiring reference-frame memory, transporting state through actions, reconciling memory after loop closure, coordinating hypotheses across columns, and transforming between frames.

Here, a column is a proposed module maintaining object-and-pose hypotheses from a sensor stream. Coordination must align explanations without counting shared evidence as independent confirmation.

The constructions are conditional. Their reviews exposed false-success routes: preserving temporary activity instead of learning, supplying the answer through labels, double-counting evidence, or combining predictions that cannot coexist.

Earlier experiments keep their original outcomes. The [corrected writer]({{ '/blog/soam-corrective-memory-writing/' | relative_url }}) improved resolving recall while remaining overconfident on ambiguous inputs. The [continuous-room screen]({{ '/blog/soam-spatial-memory-and-uncertainty/' | relative_url }}) did not establish a deployment winner. Its subsequent information-and-precision review closed that workload for architecture selection. A failed fit, an information limit and an imprecise measurement remain different findings.

The five operations have not been assembled into one learned robotic system. Compatibility with functional ideas from Thousand Brains Theory remains distinct from biological validation.

## Why the explicit comparison matters

Explicit memory computes the same joint predictions: direct graph traversal replaces the first design's propagation, and sparse probabilistic filtering replaces the second design's expanded circuit.

Neither neural implementation demonstrates a benefit that compensates for its additional structure. Explicit or hybrid joint memory therefore remains the practical reference.

A compact neural representation could still improve acquisition, inference, robustness or reuse. Comparisons must count training, installed structure, live hypotheses, replay, decoding, numerical precision and communication—not only learned weights.

## The next question is reuse across domains

My next interest is whether a common substrate can reuse experience across touch, vision, prediction, navigation and action selection without separate stores relearning the same structure.

Sharing might reduce the cost of maintaining and coordinating these capabilities; it could also cause interference or duplicate evidence. Broader functionality alone would not establish an advantage.

A competent explicit or hybrid system must receive the same opportunity to share. The question is whether recurrence preserves coherent uncertainty and reliable behavior while reducing total learning, storage, computation or communication costs. The experimental design and allocation remain unset.

*[Read the evidence report and reviewed constructions]({{ '/research/soam-learned-object-frames/' | relative_url }}).*
