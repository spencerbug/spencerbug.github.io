---
layout: page
title: "Learned Object Frames and Recurrent Memory"
permalink: /research/soam-learned-object-frames/
description: "The completed reference-frame investigation: conditional acquired object organization, persistent memory, joint uncertainty, exact controls, empirical boundaries and architecture selection."
---

<link rel="stylesheet" href="{{ '/assets/soam-object-frames.css' | relative_url }}">

This report accompanies [Learning Object Structure Through Interaction]({{ '/blog/soam-learned-object-frames/' | relative_url }}). It records the December 2, 2026 conclusion of the reference-frame investigation and its final acquired-organization review, SOAM-159.

**Result:** two explicit recurrent constructions acquire object grouping and retain coherent predictions under finite, idealized interaction laws. Exact explicit-memory controls reproduce their service. The two enumerated implementations are closed as practical neural candidates; explicit or hybrid joint memory remains the design reference. The full investigation is complete as a conditional evidence account. Broader robotic integration and a general recurrent efficiency advantage remain unestablished.

The new constructions are paper results checked by two independent researchers and a fresh judge. They are not numerical experiments or biological validation. The downloadable locked submissions preserve their original wording; the judgment qualifies the first design's prediction witness and the second design's precision claim.

## What the two designs learn

Both settings have at most six detectable feature sites, an unknown partition into rigid mechanical components, measured integer coordinates and quarter-turn rotations. Feature categories can repeat. The capacity ceiling does not reveal the true component count.

The robot addresses a currently observed contact coordinate. A supplied ideal clamp moves the entire component attached to that contact, with no incidental movement of other components. An out-of-bounds or pad-overlap outcome fails atomically. Invisible connectors supply rigidity but have no sensed appearance or collision effect. Observations include empty readings at scanned sites. Neither object membership nor persistent pad identity is an input.

<div class="rf-scroll" tabindex="0" role="region" aria-label="Comparison of the reviewed constructions" markdown="1">

| Property | Design A | Design B |
| --- | --- | --- |
| Population | Integer coordinates from −8 to 8 on each axis; initial sites in a smaller region; four feature categories | Integer coordinates from −4 to 4 on each axis; two feature categories |
| Acquisition | Complete initial site census; one intervention and subsequent masked scan | Random masks throughout; two interventions and scans |
| Persistent learning | Feature content, relative-displacement tree weights and gates over candidate partitions | Probability weights over intrinsic object inventories |
| Recurrent activity | Root-seeded propagation through each candidate relation tree | Joint probability activity over complete inventory/configuration alternatives |
| Supplied machinery | Coordinate algebra, physical law, partition/pose management | The full possible-inventory dictionary, state and transition circuitry, coordinate algebra and physical law |
| Direct control | Explicit graph traversal and joint pose inference | Sparse explicit joint posterior filtering |

</div>

The observation, prior and action laws differ between A and B; the proposals are not a merged architecture. A learns graph content from a census but explicitly enumerates groupings. B selects content within an installed exhaustive model family. Their acquired organization is operational: features are grouped by how they move under the permitted interventions. Rigidly coupled nominal objects are one addressable component; indistinguishable copies retain permutation ambiguity.

## The concrete probability-circuit mechanism

For Design B, let **m** denote an intrinsic inventory: an unordered collection of colored rigid shapes, represented up to integer translation and quarter-turn rotation. Let **c** be one physically distinct, nonoverlapping embedding of that inventory. Component permutations and template symmetries do not create duplicate physical states.

The prior is uniform over inventories, then uniform over valid embeddings conditional on each inventory. It is generally not uniform over all complete states. The circuit supplies one rate unit per admitted pair **(m,c)**. Persistent synapses **w** hold inventory probabilities; transient activity **r** holds the joint inventory-and-configuration posterior.

Let **T** transport each candidate configuration through the commanded action **a**, retaining only predecessors that predict the observed execution report **z**. Let **D** gate candidates by their agreement with the new scan **y**. The recurrent update is

$$
r_{t+1}=\mathcal N\!\left[D_{y_{t+1}}T_{a_t,z_t}r_t\right],
\qquad \mathcal N(v)=\frac{v}{\mathbf 1^{\mathsf T}v}.
$$

This advances the previous activity through action-dependent connections, conditions on actual evidence, and normalizes. Each alternative predicts its own moved component; the circuit never consults hidden true membership. A zero normalizer reports inconsistency with the model family.

After a new grounded event, pooling over current configurations provides the persistent write:

$$
w_m\leftarrow\sum_{c\in\mathcal C(m)}r_{t+1}(m,c).
$$

Continued filtering advances the existing joint state. It does not restart from the just-written marginal and count old evidence again. An event high-water mark suppresses duplicate delivery. Imagined action branches use disposable copies and have no write authority.

At the declared return boundary, all transient activity is cleared and the same inventory is independently rearranged. The new configuration is uniform over its valid embeddings. Cold initialization uses

$$
r_{\mathrm{cold}}(m,c)=\frac{w_m}{|\mathcal C(m)|},
$$

followed by conditioning on the new observations. The inventory marginal is sufficient because new placement is independent of old placement given the inventory. Clearing activity in an unchanged scene would require retaining the old joint pose belief; the same sufficiency argument would not apply.

Joint forecasts propagate one common initial alternative through the complete proposed sequence. Averaging those whole-sequence outcomes preserves correlations between predictions.

## Hand-checked retention and ambiguity witnesses

Use four identical pads at **(0,0), (1,0), (0,2), (1,2)**. In history A, a downward move of the lower-left pad moves the lower pair; an upward move of the upper-left pad moves the upper pair. In history B, the first downward move moves the left pair; a downward move of the lower-right pad moves the right pair. Full scans reveal both moved subsets. Each displaced site goes to a previously empty location, so the deduction needs no persistent pad IDs.

The histories identify two unit-length pairs or two length-two pairs respectively. After activity reset and independent rearrangement, both learners receive the same original rectangle and downward command at **(0,0)**. The former inventory can cover that rectangle only horizontally; the latter only vertically.

At the queried sites **(1,−1), (1,0), (0,1), (0,2)**, the predicted occupancy vectors are:

| Retained inventory | Joint occupancy after the action |
| --- | --- |
| Two unit pairs | (1, 0, 0, 1) |
| Two length-two pairs | (0, 1, 1, 0) |

Replacing the learned weights with the original prior removes the history-dependent difference. The current scan supplies current geometry, not the earlier learned inventory.

For the ambiguity witness, retain two unit pairs and observe the unit square **(0,0), (1,0), (0,1), (1,1)**. Horizontal and vertical pairings are the two distinct physical embeddings and have equal conditional weight. Moving **(0,0)** left yields occupancy **(0,1)** or **(1,0)** at queried sites **(1,0), (0,1)**, each with probability one half. The other two joint outcomes have zero probability. Independent marginals would assign mass to unsupported combinations.

These full-scan histories have positive probability under B's random-mask law. They establish existence, not typical identification or a feasible acquisition budget. A's separate three-color witness is valid immediately after the execution report, or after the empty post-action mask already allowed by its law. An unspecified informative scan cannot be silently omitted from that witness.

## Stability capacity and full cost

A's tree propagation reaches consistent connected features from correct seeds in at most the tree diameter. It is reachability, not noise-correcting attraction. Incorrect seeds and eliminated true branches are not repaired by that claim.

B preserves the probability simplex. Conditioning can amplify a prior error: for incoming distributions differing by **δ** in L1 distance, likelihood bounded by one and event probability **Z**, the posterior error is bounded by **2δ/Z** when both normalizers exist. Rare evidence makes this weak protection. Rounding away a possible branch may destroy the only explanation of later observations.

For **G** grid cells, capacity **K**, two features and Bell number **Bₙ** counting partitions, the exhaustive installed state count is

$$
S=\sum_{n=1}^{K}\binom Gn\,2^n B_n.
$$

The inventory label adds no multiplicity: each colored physical configuration with a partition corresponds to one canonical inventory and embedding. Dictionary construction, action wiring, all live state copies, pooling, indexing and output aggregation cost resources in addition to the learned weights.

Finite exact rational bookkeeping is possible for the specified acquisition and one independent return, but it may require enormous integers. The judgment distinguishes a common unnormalized history measure from the actual posterior normalization denominator. Normalization and multiword arithmetic remain charged.

The explicit controls compute the same predictive law. They can traverse stored relations directly or maintain supported joint hypotheses without installing every zero-mass circuit state. Worst-case ambiguity can still be expensive. This structural comparison provides no measured hardware ranking or general lower bound against recurrent compression.

Ordinary recurrent controls must retain acquired information too. The proposals allow a charged persistent episodic vector or real-event buffer with replay, optional learned adapters, and joint autoregressive output. Resetting all their acquired content or forcing independent-bit predictions would manufacture an unfair comparison. Their training success and calibration have not been measured in this paper round.

## The five-operation investigation

<div class="rf-scroll" tabindex="0" role="region" aria-label="Evidence across the five requested operations" markdown="1">

| Operation | Conditional result | Boundary |
| --- | --- | --- |
| Reference-frame memory | Acquired grouping and relative content change cold joint predictions | Finite physics, measured geometry, census or full model family; no efficient general object-discovery claim |
| Action-conditioned navigation | Acquired motion gains and polynomial field statistics support unfamiliar action-path forecasts; supplied phase algebra transports geometric codes | Direct field evaluation is an exact control; the empirical transport screen did not certify deployment |
| Loop closure | Anchored recurrent relaxation can reconcile old interior geometry under a constant-bias law; retained corrections survive reset | General learned loop recognition is unresolved; lazy explicit correction matches the conditional construction |
| Cross-column coordination | Joint hypothesis normalization and provenance-aware evidence accumulation support conditional consensus | Shared motion can make wrong pairings agree; repeated evidence and common causes must not be treated as independent |
| Frame transformations | Rigid composition, moment re-expression and conditional acquired calibration/alignment are explicit | Supplied transform families matter; finite settling need not be gauge invariant; general learned 3-D transforms are unproved |

</div>

The fixed published Vector-HaSH storage audit found an acquisition/retention-contract gap for uncertain old-binding repair. It proved neither sufficiency nor necessary information loss. Source omissions do not establish a neural impossibility theorem.

These conditional mechanisms are separate constructions, not a demonstrated integrated robot. Functional compatibility with TBT concerns object-relative content, action-sensitive access, uncertainty and inter-frame coordination. It does not validate cortical anatomy or require a literal grid-cell implementation.

## Empirical results remain unchanged

- [Study B2]({{ '/research/soam-study-b2/' | relative_url }}) supports a conventional correction benefit with frozen safeguards; coherent corruption remains difficult.
- [Study C]({{ '/research/soam-study-c/' | relative_url }}) supports the tested neural hypothesis factorization and a descriptive latency tradeoff. Its advantage is not uniquely attributable to recurrence; the compact conventional comparison remains strong.
- [Study D]({{ '/research/soam-study-d/' | relative_url }}) supports isolated acquisition, with only explicit KV passing the tested acquisition/retention conjunction. Resource differences remain part of the comparison.
- [Corrective writing]({{ '/research/soam-corrective-memory-writing/' | relative_url }}) raises resolving development recall from 578 to 1,018 of 1,024 decisions while accepting all genuinely ambiguous cases and getting 512 wrong. Those decisions are correlated, not 1,024 independent replications.
- The subsequent spatial-writing screen has no learned descriptive joint pass; an incomplete exact-delta archive limits protocol certification. It is not a population-capacity bound.
- [Continuous transport]({{ '/research/soam-spatial-memory-and-uncertainty/' | relative_url }}) remains inconclusive for joint deployment. E0 precisely misses the event standard; other requirements remain unresolved and no training-payback horizon is certified.

The paper-only follow-up separated residual information uncertainty from avoidable inference error and finite-room precision. It identified a strong public class cue, but did not establish full joint attainability or impossibility. One public-reference evaluation revision was reviewed, then closed for architecture selection because meaningful uncertainty, control competence, evaluation fidelity and decision value remained unresolved. No new empirical allocation followed.

## Architecture and cross-domain opportunity

Use explicit or hybrid memory preserving joint hypotheses as the current practical reference, with neural components where their scoped evidence justifies them. The final two constructions supply a positive functional account while failing to earn architectural selection.

Cross-domain reuse is a future hypothesis: shared learned relations might support perception, prediction, navigation and manipulation with lower combined cost than separately maintained capabilities. The explicit or hybrid comparator must also be allowed to share its information. A useful result would require reliable behavior, coherent uncertainty and total-cost accounting, including transfer, interference, acquisition, preparation and communication. This publication defines no new protocol or allocation.

## Reviewed evidence and provenance

The investigation closes at SOAM source commit **dc8ffb4**. The final designs were frozen at contract commit **d283941**, locked together at **c438f6e**, then reviewed by a fresh judge. The researchers did not see one another's submissions before locking; no reciprocal revision occurred. The judge requested no clarification. Coordinator factual prompts are disclosed in its judgment. AI review agreement is not empirical replication.

The following are unchanged plain-text copies, preserving the original mathematical notation and historical status statements. Relative project links inside them refer to the research archive; the rendered report above supplies a self-contained reading path.

- [Locked Design A]({{ '/assets/data/soam-object-frames/proposal-a.txt' | relative_url }})
- [Locked Design B]({{ '/assets/data/soam-object-frames/proposal-b.txt' | relative_url }})
- [Fresh judgment]({{ '/assets/data/soam-object-frames/judgment.txt' | relative_url }}) and [completion brief]({{ '/assets/data/soam-object-frames/completion-brief.txt' | relative_url }})
- [Full conditional investigation account]({{ '/assets/data/soam-object-frames/investigation.txt' | relative_url }})
- [SHA-256 source manifest]({{ '/assets/data/soam-object-frames/manifest.json' | relative_url }})

No new fit, simulation, generated scientific trajectory, confidence estimate or scientific allocation was used for publication. The diagrams illustrate the reviewed logical witnesses. Original empirical protocols, failed safeguards and archive deviations remain unchanged.

## Primary precedents

[RISeg v1](https://arxiv.org/html/2403.01731v1), §§III–V, provides a relevant interaction/grouping precedent using segmentation masks, tracked motion and body-frame-invariant features. Its perception scaffold is explicit. [Invariant Slot Attention](https://proceedings.mlr.press/v202/biza23a.html), ICML 2023, uses slot-centric reference frames to incorporate spatial symmetries. The reviewed methods support grouping/frame inference; neither is claimed to implement the retained, uncertainty-preserving construction above. Their contributions preclude treating interaction-based grouping or object-centric frames themselves as new discoveries.
