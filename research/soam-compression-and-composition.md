---
layout: page
title: "Composition, Cueing, and the Limits of Our Memory Results"
permalink: /research/soam-compression-and-composition/
description: "Evidence and qualifications for a reflection on compression, recurrent memory, and learned components. Measured findings are separated from a proposed mechanism."
---

<link rel="stylesheet" href="{{ '/assets/soam-composition.css' | relative_url }}">

This note accompanies [From a 3D Scanner to a Model of the World]({{ '/blog/soam-compression-and-composition/' | relative_url }}), published December 13, 2026. It synthesizes existing results and primary literature. Publication involved no new scientific fit, simulation, or experimental allocation. The diagrams in the article are conceptual illustrations.

## What the reflection claims

Learning reusable components could reduce the cost of representing new experience and provide better retrieval cues. This is a research hypothesis. It is not a demonstrated compression advantage, a theorem about intelligence, or a biological explanation established by the cited engram studies.

The evidence distinguishes persistent writing and storage, transient recurrent activity, cue-driven access, decoding, and uncertainty. Failure of one tested combination does not establish a universal limit on recurrent memory. Conversely, preserving a code or lowering prediction loss does not establish useful attraction, compositionality, or calibrated belief.

## Earlier measured evidence

- **Persistent acquisition, Study D.** Explicit key–value memory passed the combined acquisition and retention requirements; the tested recurrent writers did not. All three mechanisms learned isolated objects. The task supplied an action family, fixed sensory projection, and stable appearance correspondence. This was a scoped comparison with different storage costs, not a proof that explicit memory is always superior. [Model design, setup, results, and evidence]({{ '/research/soam-study-d/' | relative_url }}).
- **Retrieval and decoding, D-R1/D-R2.** More recurrent settling fell short of the declared practical improvement. A limited checkpoint audit found stored codes preserved despite ordinary-retrieval errors. That separates one kind of preservation from usable access; it does not certify all memories at all loads. The subsequent decoding diagnosis remained inconclusive under its precision rule. [Full report]({{ '/research/soam-retrieval-and-decoding/' | relative_url }}).
- **Corrective writing, WR2.** Replacing the cue-association weights raised resolving feature recall from 578/1,024 (56.45%) to 1,018/1,024 (99.41%). The corrected restart condition accepted all 1,024 ambiguous responses and got 512 wrong. These were correlated decisions on four exposed development banks, not 1,024 independent replications or a fresh confirmation sample. [Full report]({{ '/research/soam-corrective-memory-writing/' | relative_url }}).
- **Multiple hypotheses, Study C.** Two separate recurrent states improved probability quality relative to single-state neural controls, but did not establish the declared practical accuracy advantage over the conventional mixture. Shared parameters and separate states are not evidence for learned specialized populations cueing one another. [Full report]({{ '/research/soam-study-c/' | relative_url }}).

## Recent two-puck comparison

The article also cites SOAM-196, a completed comparison of single and joint queries about two independent motion histories. All 32 fits passed execution checks. Joint training improved the task score, but neither adaptive nor fixed pooling qualified for the claimed demand-sensitive use of both slots. No learner passed the full reliability standard.

### Model design

The adaptive and fixed models each have two independently initialized 36-unit gated recurrent units, both reading the same public event stream. Two readout probes pool over the slots and feed a common nonlinear decoder. Adaptive pooling depends on contents and query; fixed pooling depends on query alone. Both probes may select the same slot. The ordinary recurrent comparison uses one dense 72-unit gated recurrent unit. All have 288 bytes of active recurrent state and a 1,156-byte fixed projection. Ordinary recurrence has a larger parameter budget; this is not exact matching of every resource.

The four fitted conditions are adaptive pooling with mixed single/joint training, adaptive pooling with single-query training, fixed pooling with mixed training, and ordinary recurrence with mixed training. An exact public-history filter supplies the task reference. Learned parameters are frozen during evaluation, and each tape begins with reset recurrent activity.

### Experimental setup

Two visibly identified pucks occupy separate five-cell lanes. Actions are west, coast, or east. Each puck has a hidden rule that either retains velocity or sets velocity directly from the command. Observations expose lane identity, action, position, and contact, through a fixed projection of 17 encoded features. The geometry and exploration schedule are supplied. Hidden velocity and motion rules are not learner inputs. Component discovery is therefore untested.

Eight independent roots, 19501–19508, pair the four conditions. Each root uses 128 training, 32 development, and 32 test interleavings from disjoint slices of 924 possibilities; each selected interleaving includes all 16 law/probe arrangements. Each fit receives 400 updates, for 12,800 updates total. Development selects the diagnostic policies; held-out test evaluation follows acceptance of all fits. The task measures one-step prediction from interleaved histories, not autonomous exploration, multistep control, or retention through subsequent learning.

Adaptive mixed training achieved joint loss of 0.133 nats per puck when both histories resolved their rules, versus 0.160 for fixed mixed and 0.146 for ordinary mixed. Its paired gain over fixed mixed was 0.027, with a 95% interval of [0.005, 0.050]; the gain over ordinary mixed was 0.013 [−0.055, 0.081]. These are root-level paired intervals.

The primary demand gap—joint restriction cost minus average singleton restriction cost—was 0.072 [0.031, 0.113]. Its lower bound missed the required 0.05 margin. The cost of using the better forced-slot output on a joint query was only 0.006 [−0.008, 0.020], below that practical margin. That “better” output is selected by an evaluator with the correct outcome; it is not an inference-time policy available to the agent. Evidence-swapping probes also changed the supposedly untouched puck's predictions, revealing interference. The findings support withholding the proposed architectural claim, not asserting that one slot is universally sufficient.

Science consumed 85.286 CPU seconds and 87.749 active wall seconds across 33 processes, including final evaluation. Python 3.12.13, PyTorch 2.14.1, and NumPy 2.5.4 ran on one deterministic CPU thread. These are recorded study costs, not costs of writing or rendering this publication.

These results are summarized from the completed SOAM-196 report and its saved decision. The original run artifacts remain in the research archive; this publication does not distribute the internal archive or add a new replication.

## Primary literature and the inference boundary

**Thousand Brains and Monty.** The [learning-module documentation](https://docs.thousandbrains.org/docs/learning-modules) and [hierarchy discussion](https://docs.thousandbrains.org/docs/other-aspects) describe object-centered reference frames, identity/pose communication, and using modeled objects as higher-level features. They motivate the compositional interpretation. They are not validation of the SOAM mechanism.

**Compression.** The [information-bottleneck paper](https://arxiv.org/abs/physics/0004057) formalizes compact representations that preserve information about a specified relevance variable. The article's broader sensorimotor interpretation is a conceptual extension, not a result of that paper. Reusable dictionaries, instance bindings, residual detail, parameters, and access machinery must all count toward a compression claim.

**Cortical memory.** [Lee et al., Neocortical synaptic engrams for remote contextual memories](https://www.nature.com/articles/s41593-022-01223-1), concerns mouse contextual fear memory, progressive prefrontal engram connectivity, and hippocampal contributions. Memory age is not animal developmental age. It does not establish raw sensory recording in individual cortical columns or reduced hippocampal demand caused by reusable components.

**Prior structure.** [Tse et al., 2007](https://pubmed.ncbi.nlm.nih.gov/17412951/) and [Tse et al., 2011](https://pubmed.ncbi.nlm.nih.gov/21737703/) support a role for established schemas in rapid acquisition and cortical involvement in new learning. A schema need not be the component hierarchy proposed here.

**Distributed engrams.** [Roy et al., 2022](https://www.nature.com/articles/s41467-022-29384-4) provides evidence for distributed engram ensembles and stronger recall with multiple-ensemble activation. It does not demonstrate the proposed computational exchange rule, a compression advantage, or learned reusable components.

## Proposed next direction

As of this publication's source check, SOAM-197 owns an in-progress paper design for learned components and mutual cueing. No implementation or scientific fit has run. Its question is whether recurrent populations acquire parts that transfer across poses and companions, then improve prediction through exchanging partial representations.

The proposed comparison includes a recurrent-exchange candidate, a control retaining local computation without other-population information, a competent centralized recurrent predictor, and an explicit-cache alternative. The paper design proposes matched sensory evidence and training exposure, full memory/compute accounting, component-transfer interventions, and causal communication checks. These are planned controls, not completed achievements or evidence that the pilot's resource allocation is feasible.

This reflection does not freeze a protocol, authorize new fits, pass a gate, or replace the current integrated sensorimotor effort. It records the architectural question and preserves simpler explanations. More efficient access to stored information would be useful even without compression; demonstrating compression would require a separate total-cost and retained-information comparison.

## Acronym glossary

**SOAM:** Self-Organizing Attractor Memory. **CPU:** central processing unit. **D-R1/D-R2:** Study D's first recurrent-retrieval and second decoding investigations. **WR2:** the second corrective-writer study, evaluating ordinary retrieval. A **nat** is a natural-log unit of information or log loss. **Adaptive mixed**, **Adaptive single**, **Fixed mixed**, and **Ordinary mixed** name the pooling and training conditions defined above. **A** and **B** denote the two puck lanes, not learned component classes.
