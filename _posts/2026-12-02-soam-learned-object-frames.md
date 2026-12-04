---
layout: post
title: "Learning Object Structure Through Interaction"
date: 2026-12-02 08:00:00 -0600
permalink: /blog/soam-learned-object-frames/
description: "A completed reference-frame investigation shows how interaction can teach persistent object structure and preserve ambiguous predictions. Recurrent constructions work under explicit conditions; their practical advantage remains a question for broader reuse."
---

<link rel="stylesheet" href="{{ '/assets/soam-object-frames.css' | relative_url }}">

A robot that learns through experience needs to remember more than a picture. It needs to learn which features belong together, how their relationships survive movement, and what an action will change. That knowledge should remain available after the activity used to acquire it has disappeared.

Our reference-frame investigation now has a concrete mathematical answer to part of that problem. **Under specified sensing and manipulation conditions, recurrent memory constructions can acquire object grouping, retain it, and use it to predict different outcomes from identical current observations.** They can also preserve multiple coherent explanations when the observations do not distinguish them.

That is a useful foundation for the practical robotics direction. The same investigation also gives us a clear comparison: explicit probabilistic memory reproduces these constructions' predictions. Their particular neural realizations do not yet justify their cost. The [companion report]({{ '/research/soam-learned-object-frames/' | relative_url }}) connects this result to the broader investigation, with equations, conditions, reviewed designs and earlier empirical evidence.

## What experience contributes beyond the current view

### What exists in the environment

The example takes place in a deliberately small **two-dimensional workspace with 9 × 9 possible pad locations**. Both coordinates run from −4 to +4, measured relative to a calibrated robot body. Think of a square board viewed from above. The board is the whole modeled spatial environment: there is no modeled room beyond it, furniture, textured background or stream of unrelated data. Its boundary is a limit on allowed pad locations, not a simulated wall surface.

The particular scene has **four detectable pads and 77 empty locations**. The wider task permits one to six pads. Each pad carries a fixed feature category, called **α** or **β**; these are just two distinguishable sensor readings, such as two idealized contact types. All four pads here have the same category, α. The sensor does not receive a unique pad ID.

Some pads belong to the same rigid component. In this toy world, an object is represented only by its pad locations, feature categories and the hidden constraint that those pads move together. There is no modeled solid surface between them. A line connecting two pads in a later drawing depicts that rigidity or an inferred grouping; it is not a visible sensor feature or a neural connection. **The dots are locations of features in the world, not neurons whose positions are being changed.**

### What moving an object changes

A scan reports **empty, α or β at each inspected location**. A full scan can be laid out as a 9 × 9 matrix, with rows and columns corresponding to spatial coordinates. Equivalently, those entries could be flattened into a vector, or the occupied coordinates listed together with the inspected region. Those are ways to encode the same observation; this paper construction does not fix a particular software array layout. A partial scan also needs a mask saying which locations were inspected: **unobserved is different from observed empty**.

**In the illustrated examples, each scan sees the entire environment at once.** The learner receives exact before-and-after spatial snapshots, not continuous video or a report identifying which pads moved. Their current locations are fully visible; **which pads are connected remains hidden**. Comparing snapshots with the measured action and the supplied rigid-motion rule provides evidence about that grouping.

The broader observation law chooses each scan's inspected locations uniformly from all subsets of the workspace, independently of the hidden scene. Such a subset can be scattered; it is not necessarily a contiguous flashlight beam or sensory patch. The complete scans used here are selected logical examples, not typical scans or evidence of reliable learning across that broader population. **These examples do not demonstrate discovering an object by exploring successive local patches.** That capability would require a separately specified study and new evidence.

The two panels below show full scans before and after moving the lower horizontal pair down one unit. They display the entire workspace. Each square represents one possible pad location, **α means the location contains a pad, and · means it was inspected and found empty**. A dot for an empty entry is different from the filled circles used for pads in the later geometry drawings.

<div class="rf-grid">
  <figure class="rf-figure">
    <img src="{{ '/assets/figures/soam-object-frames/contact-scene.svg' | relative_url }}" alt="Complete 9 by 9 sensor matrix before movement. Coordinates on each axis range from minus 4 to plus 4. Alpha appears at (0,0), (1,0), (0,2), and (1,2); the other 77 entries are observed empty." width="400" height="490">
    <figcaption><strong>Before:</strong> four identical α readings form a rectangle one unit across and two units high. The other entries are measured empty space. The matrix contains no connection labels.</figcaption>
  </figure>
  <figure class="rf-figure">
    <img src="{{ '/assets/figures/soam-object-frames/contact-scene-after.svg' | relative_url }}" alt="Complete sensor matrix after the lower horizontal pair moves down. Locations (0,0) and (1,0) change from alpha to empty; (0,-1) and (1,-1) change from empty to alpha. The upper two alpha readings and all other locations stay unchanged." width="400" height="490">
    <figcaption><strong>After, for the horizontal-pair case:</strong> the lower two pads are one row lower. Outlined cells mark the four changed readings. Each pad still has feature α; its location has changed.</figcaption>
  </figure>
</div>

For example, the reading at **(0,0)** changes from **α to empty**, while **(0,−1)** changes from **empty to α**. The other moving pad produces the same changes at x = 1. Only four matrix entries change; there are still four pads. No feature value turns into a different feature, and no neuron moves across a network. The old and new spatial readings give the learner evidence about which pads moved together. Empty readings matter: they show where pads disappeared and rule out additional detectable pads in this full scan.

“Down” means decreasing the spatial y coordinate by one grid unit, not falling under gravity. The later geometry diagrams **zoom in on the central part of this same workspace** and draw pads as filled circles. Their cropped edges are not the environment boundary.

**What an action does.** The robot grasps a pad at a currently observed coordinate and commands a one-cell move. The supplied ideal grasp moves the entire rigid piece attached to that pad; every other piece stays still. The robot knows whether the grasp and move succeeded, but must infer which other pads moved by comparing scans. The illustrated moves all succeed. In the full task, a move that would put pads outside the workspace or on another piece's pads fails without moving anything. Invisible connections have no collision effect, and the model excludes incidental pushing or dragging of other pieces.

### What experience adds to those readings

**1. Learn from two actions and their scans.** Compare two possible histories, starting from the same scan. In history A the hidden connections join the horizontal pairs; in history B they join the vertical pairs. Those connections are facts about the environment that the learner must discover. The first command is identical in both histories: grasp the lower-left pad and move down. Its different observed effects reveal different attached pieces. A second action reveals the remaining pair.

In these drawings, **filled dots are pad positions after the action; hollow dashed circles mark the positions just vacated; arrows show displacement; an orange ring marks the grasp location before movement**. Within each history, grid coordinates and spacing stay fixed. These marks explain the comparison to the reader; they are not labels given to the learner.

<div class="rf-grid">
  <figure class="rf-figure">
    <img src="{{ '/assets/figures/soam-object-frames/learn-unit-pairs.svg' | relative_url }}" alt="History A, observed learning steps. First, grasp (0,0) and move down: both lower pads move to y=-1. Then grasp (0,2) and move up: both upper pads move to y=3. The two rigid pairs each have a one-unit separation." width="360" height="640" loading="lazy">
    <figcaption><strong>History A:</strong> moving the lower-left pad reveals the lower pair; moving the upper-left reveals the upper pair. Memory retains two pairs whose pads are one unit apart.</figcaption>
  </figure>
  <figure class="rf-figure">
    <img src="{{ '/assets/figures/soam-object-frames/learn-long-pairs.svg' | relative_url }}" alt="History B, observed learning steps. First, grasp (0,0) and move down: the left pads move from y=0 and 2 to y=-1 and 1. Then grasp (1,0) and move down: the right pads also move to y=-1 and 1. The two rigid pairs each have a two-unit separation." width="360" height="640" loading="lazy">
    <figcaption><strong>History B:</strong> the same first action reveals the left pair; moving the lower-right reveals the right pair. Memory retains two pairs whose pads are two units apart.</figcaption>
  </figure>
</div>

In these particular moves, each displaced pad lands on a previously empty site, so complete before-and-after scans reveal the moved subsets without persistent pad identities.

**2. Keep the learned structure, clear temporary activity.** The environment independently rearranges the same pieces while the learner's temporary neural activity is reset. The stored grouping and pad separations survive; the old pose estimates do not. Consider a return in which the new scan happens to show the **same original rectangle** in both histories. The diagram below starts from that return scan, not from the last learning position above.

**3. Predict the same new action.** Again grasp the current lower-left pad and move down one unit. Memory A's one-unit pairs must lie horizontally to fit this rectangle, so it predicts that the lower-right pad moves too. Memory B's two-unit pairs must lie vertically, so it predicts that the upper-left pad moves. The after-action panels below are **predictions before seeing the result**, whereas the learning panels above show observations used to acquire memory.

Dashed orange links now show the grouping inferred from memory. The sensor still sees only pad positions.

<div class="rf-grid">
  <figure class="rf-figure">
    <img src="{{ '/assets/figures/soam-object-frames/unit-pairs.svg' | relative_url }}" alt="Return prediction using memory A. Before: the original rectangle, with inferred horizontal pairs. After moving the lower-left pad down: both lower pads are at y=-1; both upper pads stay at y=2. Outlines mark the old lower positions." width="360" height="540" loading="lazy">
    <figcaption><strong>Memory A predicts:</strong> the lower pair moves down; the upper pair stays. Dashed orange links show inferred grouping, not sensed connectors.</figcaption>
  </figure>
  <figure class="rf-figure">
    <img src="{{ '/assets/figures/soam-object-frames/long-pairs.svg' | relative_url }}" alt="Return prediction using memory B. Before: the identical rectangle, with inferred vertical pairs. After moving the lower-left pad down: the left pads are at y=-1 and 1; the right pads stay at y=0 and 2. Outlines mark the old left positions." width="360" height="540" loading="lazy">
    <figcaption><strong>Memory B predicts:</strong> the left pair moves down; the right pair stays. Current contacts and the commanded action are identical to A's.</figcaption>
  </figure>
</div>

**The prediction difference comes from retained experience.** The new scan tells each memory where pads are now; it does not reveal which pads belong together. Replacing the learned memory with the original prior removes the history-dependent difference.

These are static illustrations of a [hand-checked logical example]({{ '/research/soam-learned-object-frames/#hand-checked-retention-and-ambiguity-witnesses' | relative_url }}), not output from a trained robot or a simulation. Exact geometry, rigidity and the ideal grasp are supplied assumptions. Here, an “object” means a rigid component that this action moves together, not a discovered semantic category. The selected histories use complete scans; the wider finite observation law allows partial scans and leaves unobserved structure uncertain. The example establishes a possible acquisition-and-retention mechanism, not an average success rate. Detecting these features in camera images, separating them from background clutter and navigating a room remain outside this example.

## What persists and what recurs

There are three different representations here. The **environment** has pad positions and a hidden grouping. The **observation** contains measured feature readings and their spatial coordinates, as in the matrices above. The **memory** represents possible explanations of those readings and predictions about subsequent actions. Giving the observation a matrix or vector layout does not give it the hidden grouping.

A reference frame expresses a feature's location relative to something: a sensor, a body or an object. Object-relative relationships can persist while an object's current pose changes. The mechanism must keep those two roles distinct.

The two independent designs explored different ways to do this. One writes observed features and relative displacements into a bank of candidate relational graphs. Recurrent activity follows those relations to reconstruct an object's possible placement. Interaction removes groupings inconsistent with the evidence.

The other installs a finite circuit covering all admitted object inventories and configurations. Its persistent weights learn how much evidence supports each inventory. Its evolving activity represents where those objects might currently be. Actions transport that activity; new measurements condition it. Summing over possible current placements writes the updated inventory probabilities into persistent memory.

In that second construction, the activity is a vector with one entry for each **whole candidate inventory-and-placement combination**, not one entry for each visible pad or grid location. An action changes the probabilities assigned to candidate configurations; the circuit's units remain in place. The earlier pad diagrams illustrate the environment and its observations, not this much larger neural state vector. The first construction's internal relational graphs are another representation again.

```mermaid
flowchart TD
    A["1. Observe contacts and execute an action"] --> B["2. Update joint object and pose hypotheses"]
    B --> C["3. Write supported object structure"]
    C --> D["4. Clear activity and independently rearrange objects"]
    D --> E["5. Rebuild hypotheses from memory and new contacts"]
    E --> F["6. Predict a whole action sequence without writing"]
    B -->|"Next real observation"| B
```

This diagram describes the probability-circuit construction. Its installed catalogue is substantial supplied structure: learning selects among an exhaustive family. The graph construction instead starts with a complete census of feature sites and explicitly manages candidate groupings. Both make the acquisition rule inspectable, and both have serious scaling costs.

The reset also has a precise meaning. The objects are independently rearranged, so their old poses no longer help predict their new placements once the intrinsic inventory is known. Discarding pose information in an unchanged scene would be a different problem and could lose useful evidence.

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

The completed research account covers five connected operations: acquiring reference-frame memory, transporting state through executed actions, reconciling memory after loop closure, coordinating hypotheses across columns, and transforming between frames.

Here, a column means a proposed module that maintains its own object-and-pose hypotheses from a sensor stream. Coordination asks how such modules can align their explanations without treating shared evidence as independent confirmation.

The resulting mechanisms are conditional. We have explicit constructions for acquired relations, action-sensitive prediction, durable correction and evidence-aware consensus. We also know several ways a convincing demonstration can go wrong: preserving temporary activity instead of learning, supplying the answer through geometry or labels, counting the same evidence repeatedly, or evaluating independent predictions that cannot coexist in one possible world.

Earlier experiments keep their original outcomes. The [corrected writer]({{ '/blog/soam-corrective-memory-writing/' | relative_url }}) improved resolving recall while remaining overconfident on ambiguous inputs. The [continuous-room screen]({{ '/blog/soam-spatial-memory-and-uncertainty/' | relative_url }}) did not establish a deployment winner. Its subsequent information-and-precision review closed that workload for architecture selection. A failed fit, an information limit and an imprecise measurement remain different findings.

Together, this is a defensible account of how particular mechanisms can work and where their claims stop. It does not yet assemble all five operations into one learned robotic system. Compatibility with the functional ideas of Thousand Brains Theory also remains distinct from biological validation.

## Why the explicit comparison matters

The strongest control stores the same uncertain object structures explicitly and computes the same joint predictions. Direct graph traversal replaces the first design's propagation; sparse probabilistic filtering replaces the second design's expanded circuit.

That equality is informative. The learned content and the recurrent activity are now specified well enough to compare, rather than attributing success to recurrence simply because a network was present. For these two enumerated implementations, no demonstrated benefit compensates for their additional structure. We therefore retain explicit or hybrid joint memory as the practical design reference.

This leaves room for useful neural mechanisms. A compact representation could earn its place through measured improvements in acquisition, inference, robustness or reuse. Its comparison must count training, installed structure, live hypotheses, replay, decoding, numerical precision and communication as well as the learned weights.

## The next question is reuse across domains

My next interest is whether a common substrate can support functions that we currently study separately. Could experience acquired through touch help visual recognition? Could learned object relationships support prediction, navigation and action selection without separate stores relearning the same structure?

One plausible source of advantage is the cost of maintaining and coordinating those capabilities together. An isolated task may conceal a benefit that appears when the same learned structure serves several demands. Sharing could also create interference or duplicate evidence, so broader functionality alone would not establish an advantage.

The useful comparison will give a competent explicit or hybrid system the same opportunity to share information. We would then ask whether the recurrent substrate retains coherent uncertainty and reliable behavior while reducing total learning, storage, computation or communication costs. That is a promising next research question. Its experimental design and allocation remain to be set.

For now, we have a concrete starting point: acquired object structure can survive a reset, influence action-dependent predictions, and preserve ambiguity. The next architectural decision can build on that precise service and ask what broader reuse adds.

*[Read the evidence report and reviewed constructions]({{ '/research/soam-learned-object-frames/' | relative_url }}).*
