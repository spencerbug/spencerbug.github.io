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

Imagine four identical contact pads arranged at the corners of a rectangle. The horizontal spacing is one unit; the vertical spacing is two. The pads may be connected into pairs by invisible rigid links. Looking at their positions does not reveal those links.

In one earlier interaction history, moving a lower pad moves the whole lower pair. Another action moves the upper pair. Those observations establish two objects, each with two pads one unit apart.

In a different history, the left pair moves together and then the right pair moves together. Those observations establish two objects whose pads are two units apart. The robot discovers the moved subsets from before-and-after scans; it receives no object-membership labels.

Now clear all temporary activity and independently rearrange the objects. Show both memories the **same original rectangle**, then issue the same action: grasp the lower-left pad and move it down one unit.

The first memory predicts that the lower-right pad will move too. The second predicts that the upper-left pad will move. The current contact pattern and action are identical. **The difference comes from the retained object structures acquired earlier.**

<div class="rf-grid">
  <figure class="rf-figure">
    <img src="{{ '/assets/figures/soam-object-frames/unit-pairs.svg' | relative_url }}" alt="After learning two unit-length pairs, the identical rectangle implies horizontal pairing. Moving the lower-left pad down moves the lower-right pad too." width="320" height="440">
    <figcaption>Memory from history A: two unit-length pairs. Dashed links show the inferred grouping, not a sensed connector.</figcaption>
  </figure>
  <figure class="rf-figure">
    <img src="{{ '/assets/figures/soam-object-frames/long-pairs.svg' | relative_url }}" alt="After learning two length-two pairs, the same rectangle implies vertical pairing. Moving the lower-left pad down moves the upper-left pad too." width="320" height="440">
    <figcaption>Memory from history B: two length-two pairs. The same action has a different predicted effect.</figcaption>
  </figure>
</div>

These are diagrams of a hand-checked logical example, not output from a trained robot or a simulation. The construction assumes exact measured contact geometry, rigid components and an ideal grasp that moves only the attached component. The example uses complete scans; the wider finite observation law allows partial scans and leaves unobserved structure uncertain. It establishes a possible acquisition-and-retention mechanism, not an average success rate.

## What persists and what recurs

A reference frame expresses a feature's location relative to something: a sensor, a body or an object. Object-relative relationships can persist while an object's current pose changes. The mechanism must keep those two roles distinct.

The two independent designs explored different ways to do this. One writes observed features and relative displacements into a bank of candidate relational graphs. Recurrent activity follows those relations to reconstruct an object's possible placement. Interaction removes groupings inconsistent with the evidence.

The other installs a finite circuit covering all admitted object inventories and configurations. Its persistent weights learn how much evidence supports each inventory. Its evolving activity represents where those objects might currently be. Actions transport that activity; new measurements condition it. Summing over possible current placements writes the updated inventory probabilities into persistent memory.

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
