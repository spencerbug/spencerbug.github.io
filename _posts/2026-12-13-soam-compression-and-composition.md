---
layout: post
title: "From a 3D Scanner to a Model of the World"
date: 2026-12-13 00:00:00 -0600
permalink: /blog/soam-compression-and-composition/
description: "A personal reflection on Thousand Brains Theory, intelligence as useful compression, and what SOAM's memory experiments have—and have not—shown."
---

<link rel="stylesheet" href="{{ '/assets/soam-composition.css' | relative_url }}">

I spent about a year trying to understand Thousand Brains Theory and where the intelligence was supposed to come from. Even after I could follow much of the machinery—features, locations, reference frames, movements—it still looked to me like an elaborate 3D scanner.

A system encounters an object, moves around it, and builds a representation of its surfaces. Later, it recognizes the object from a few observations. I could see why that was useful. I had a harder time seeing how it connected to the broader ambition of intelligence.

It took another year for compositionality to become the central idea for me.

If a system can discover reusable parts of experience, it can use what it already knows to explain something new. A partial observation can suggest a component. That component can predict what else should be present, where it should be, and which movement would help resolve the uncertainty. The representation becomes useful beyond recognizing a previously scanned object.

That shift has changed how I think about our SOAM research. I am increasingly interested in memory as learned structure that makes later experience easier to interpret. The experiments have also made me more careful about assuming that a recurrent network will provide that structure merely because it can store associations.

This is a reflection on that change in perspective. The [companion evidence note]({{ '/research/soam-compression-and-composition/' | relative_url }}) separates the measured results, the neuroscience that motivates the questions, and the mechanism we are proposing to investigate.

## The tempting picture of intelligence in reverse

The thought that started this discussion was a contrast between language models and embodied learning.

In text pretraining, we start with an enormous collection of human-produced language. We turn text into tokens and train a model to predict them. The resulting representations capture regularities in those records. Much of the experience that produced the language belongs to other people, upstream of the training data. This is the familiar starting point of autoregressive language modeling, although current systems can also train on images, audio, actions, and other signals. [Brown et al., 2020](https://arxiv.org/abs/2005.14165); [RT-2, 2023](https://arxiv.org/abs/2307.15818).

An embodied learner has a different starting point: observations, movements, and their consequences. It can discover relations through interaction, with language becoming part of that learning as well.

My first description was that these were the same process in reverse: experience becomes intelligence and then language in humans; language becomes intelligence and then perception in a language model. It is a memorable picture, but too tidy.

Humans do not finish building intelligence and then attach language. Perception, action, social learning, and language develop together; even infants who cannot yet speak show understanding of familiar words. [Bergelson and Swingley, 2012](https://bergelsonlab.fas.harvard.edu/publication/6-9-months-human-infants-know-meanings-many-common-nouns). Language is also selective: a book does not preserve every sensation or action that produced its author's understanding. Learning from that book cannot be the literal inverse of living those experiences. And modern multimodal systems already blur the boundary between these routes.

<div class="composition-pair" markdown="1">
<div class="composition-panel" markdown="1">

**The first intuition · deliberately oversimplified**

<img class="composition-diagram" src="{{ '/assets/figures/soam-composition/first-intuition.svg' | relative_url }}" alt="The oversimplified model: language tokens to geometry, intelligence, and perception; sensory experience to geometry, intelligence, and language." width="340" height="610" loading="lazy">

This makes development look like a reversible sequence of completed stages.

</div>
<div class="composition-panel" markdown="1">

**A better picture · coupled learning processes**

<img class="composition-diagram" src="{{ '/assets/figures/soam-composition/coupled-learning.svg' | relative_url }}" alt="Text prediction learns from human-produced records. Embodied learning cycles through world, observations, representations, and actions, with language and social learning developing alongside it." width="340" height="675" loading="lazy">

Learning objectives and access to experience differ. Multimodal and robotic systems can combine these routes.

</div>
</div>

*Figure 1. Conceptual illustrations, not anatomical diagrams or trained-model outputs. “Geometry” here means relationships in a learned representation; it does not imply one universal geometry shared by brains and language models.*

The useful distinction is where the evidence comes from. SOAM's interest is in representations acquired through a learner's own sensorimotor experience, including the ability to act to obtain missing evidence. That seems complementary to what language models learn from the accumulated records of other people's experience.

## Compression that earns its keep

The phrase I keep coming back to is **intelligence through useful compression**.

Imagine a stream of observations: a feature at a location, a movement, another feature at another location. A literal recorder can retain each encounter. A more structured memory might learn that several features belong to a wheel, that the same wheel structure appears in different places, and that wheels participate in larger assemblies.

The next car then needs a description of its components and their relationships, plus whatever differs from the existing models. It need not require a wholly independent account of every familiar detail.

But “four wheels” is not enough. The system must preserve which wheel is where, which car it belongs to, and what is different about this instance. Those bindings cost memory too. So does the library of components. Compression only becomes meaningful when we count the whole representation and specify what information must survive.

<img class="composition-diagram" src="{{ '/assets/figures/soam-composition/useful-compression.svg' | relative_url }}" alt="Reusable components still need instance bindings, relations, and differences to describe this car. Prediction guides the next observation." width="380" height="642" loading="lazy">

*Figure 2. An illustrative learning loop. The component names are supplied for the reader, not claimed as categories discovered by SOAM. A shorter description is useful only if it preserves the distinctions needed for prediction and action; this figure reports no measured compression ratio.*

That last condition matters. A system could achieve a wonderfully short representation by treating every cup as identical, then fail whenever material, weight, contents, or fragility mattered. The interesting compression preserves relevant distinctions and makes them available when needed. The information-bottleneck framework formalizes one version of this tradeoff: reduce a representation while preserving information about a specified target. Choosing that target is part of the problem. [Tishby, Pereira, and Bialek](https://arxiv.org/abs/physics/0004057).

This is why compression feels like a useful intuition to me, but not a complete definition of intelligence. A compressed archive alone does not tell an agent how to test a hypothesis, choose an action, or recognize when its model is wrong. An embodied learner also has to discover what is worth preserving as its tasks change.

The Thousand Brains framework helped me see how composition could connect these ideas. In Monty's account, a learning module can represent an object in its own reference frame and communicate an identity and pose. At a higher level, an already modeled object can serve as a feature in a larger model. Reuse across levels offers a route beyond a catalogue of unrelated scans. That architectural idea is distinct from demonstrating unrestricted abstraction or intelligence. [Learning modules](https://docs.thousandbrains.org/docs/learning-modules); [hierarchy and other aspects](https://docs.thousandbrains.org/docs/other-aspects).

## Learning what is there, and learning what to do

There is a tension here that I do not think we can ignore. If usefulness shapes representation, how do we keep a desire from changing what the system believes it observed?

My initial way of expressing the boundary was: prediction errors refine representation; rewards and consequences change behavior. Consider a robot spilling a glass of milk. Wanting the milk to remain in the glass should not become evidence that it did.

But the spill can expose different mistakes. If the robot confused a flexible container with a rigid one, its object representation may need to change. If it identified the glass correctly but predicted the wrong response to its grip or motion, its model of dynamics needs to change. If it accurately predicted the risk and chose the action anyway, the problem may lie in its policy or valuation of the outcome. “Grasp more firmly” is only one possible correction; it could be wrong for a fragile glass or irrelevant to sloshing.

So I still find the distinction useful, but I would now describe it as a separation of roles and learning signals, rather than separate physical stores. Prediction concerns what is likely to happen under an action. Valuation concerns which consequences matter. Behavior uses both.

Brains tightly couple perception and action. Even within cortical layer 5, different projection populations have different relationships to perceptual detection and downstream pathways. That anatomy makes a clean software partition an imperfect biological analogy; it does not make sensory evidence interchangeable with a desired outcome. [Takahashi et al., 2020](https://pubmed.ncbi.nlm.nih.gov/32747790/).

The engineering boundary I want to preserve is simpler: a goal may direct attention, select an experiment, or change a decision threshold. It must not silently turn a predicted or desired observation into a measured one.

## What our memory experiments actually say

Repeated failures can start to feel like evidence of a fundamental limit. We have had enough difficulty making recurrent memory behave as a reliable recorder that I have wondered whether we are asking it to do the wrong job.

Our results do support skepticism about the mechanisms we tested. In the [persistent-acquisition study]({{ '/research/soam-study-d/' | relative_url }}), an explicit key–value memory passed the combined acquisition and retention requirements while the tested recurrent writers did not. In [later retrieval work]({{ '/research/soam-retrieval-and-decoding/' | relative_url }}), additional settling failed to deliver the declared practical improvement. A network could converge and still retrieve the wrong answer.

But the history is more interesting than “recurrence cannot remember.” A limited audit found stored codes preserved despite errors in ordinary recall. In another series, [correcting the writer]({{ '/research/soam-corrective-memory-writing/' | relative_url }}) raised recall on resolving observations from 56.4% to 99.4%, with the representations and retrieval dynamics held fixed. It still failed the ambiguity requirement: when the evidence could not distinguish the alternatives, it was too willing to commit.

That combination matters. A failure can occur in writing the association, preserving it, finding it from the available cue, or decoding the recovered state. Better resolving recall does not automatically produce trustworthy uncertainty. These studies do not establish a universal storage limit for recurrent systems, and finite unsuccessful training cannot by itself establish one.

More recently, a two-puck study improved joint prediction through joint training, but its interventions did not establish reliable use of both memory slots. The task supplied the puck identities; it did not test discovery of reusable parts. Better predictions and a diagram with two populations are insufficient evidence of compositionality. The [evidence note]({{ '/research/soam-compression-and-composition/#recent-two-puck-comparison' | relative_url }}) records that result and its scope.

Arbitrary association tasks remain useful precisely because they are demanding. If a random key is paired with an independent random payload, there may be little reusable structure in the association itself. The task tests storage and access without letting meaningful regularities do the work. A hypothesis about compositional learning needs an additional test where structure exists and the learner must discover it. Changing the question must not erase the earlier failures.

## What the brain evidence does—and does not—give us

A paper on [neocortical synaptic engrams for remote contextual memories](https://www.nature.com/articles/s41593-022-01223-1) brought this tension into focus for me. It reports strengthening of connections between prefrontal engram neurons as contextual fear memories mature in mice, with a role for hippocampal signals in that process.

My first interpretation ran ahead of the evidence. Perhaps early experience contains many unfamiliar pieces that require extensive hippocampal binding, while later reusable components make an experience easier to assemble and retain in cortex.

That remains an interesting hypothesis. It is not what this paper establishes. “Initial” and “remote” refer to the age of a memory, not simply to a young animal versus a mature one. The study did not measure a compression ratio, a hierarchy of components, or raw sensory recordings stored inside individual cortical columns.

Research on schemas provides a closer connection to the reuse idea. In rat flavor–place tasks, previously acquired structure supported rapid assimilation of new associations; related work implicated cortical mechanisms in learning schema-consistent information. Those findings motivate a question about how prior structure changes memory formation, without proving the particular component mechanism I have in mind. [Tse et al., 2007](https://pubmed.ncbi.nlm.nih.gov/17412951/); [Tse et al., 2011](https://pubmed.ncbi.nlm.nih.gov/21737703/).

There is also evidence for memory engrams distributed across multiple brain regions. A brain-wide mouse study found that activating multiple engram ensembles could produce stronger recall than activating an individual ensemble. That supports taking distributed participation seriously. It does not identify those ensembles as reusable parts or demonstrate our proposed cueing algorithm. [Roy et al., 2022](https://www.nature.com/articles/s41467-022-29384-4).

The biological evidence therefore does not contradict our engineering results. It shows that brains achieve memory using mechanisms we have only partially captured. Synaptic change, transient recurrent activity, retrieval cues, and coordination between regions are different parts of that account. Our simplified models can fail without neuroscience being wrong—and without anatomy guaranteeing that the next model will work.

## The possibility I want to explore next

The question I want to pursue is whether recurrent populations become more useful when they learn reusable components and help cue one another.

One partial representation might narrow which other representation is relevant. In return, that second representation might resolve a relation the first could not determine alone. The benefit could come from learning a better representation, from accessing existing information more effectively, or from both. We need to distinguish those possibilities.

<img class="composition-diagram" src="{{ '/assets/figures/soam-composition/mutual-cueing.svg' | relative_url }}" alt="Two populations exchange partial representations from observed history, produce a prediction with uncertainty, and test it against new evidence." width="420" height="670" loading="lazy">

*Figure 3. Proposed functional roles, not a demonstrated SOAM mechanism or a map of cortical areas. Messages are transformations of already available evidence. Agreement after message exchange is not an additional independent observation.*

The danger is that mutually cueing populations could simply persuade one another. If A sends a guess to B, and B returns the same guess with more confidence, no new evidence has appeared. The system needs to preserve the difference between a shared inference and independent support. This connects directly to the earlier concern about preferences distorting perception.

As of December 13, the repository contains a paper design for a bounded study of learned components and mutual cueing. **It has not been implemented or run.** The intended question is whether components learned from observations and executed actions transfer to new combinations, and whether exchanging representations contributes causally to prediction. A competent ordinary recurrent model and an explicit-memory alternative remain serious competing explanations.

The key comparison will have to account for information, memory, and computation. Removing communication must not merely remove an equivalent amount of useful computation; an intervention on exchange needs a suitable control. And success cannot mean only that the final loss went down. We need evidence that learned structure is reused, that communication helps, and that the representations retain the correct bindings and uncertainty.

For now, explicit memory remains an important reference, and our negative results remain negative. The possibility I want to understand is whether learned structure can make the next experience cheaper to interpret, easier to remember, and more useful for action.

Two years ago, I was trying to understand how a collection of feature maps could amount to intelligence. Today, I am asking how experience can create reusable structure that helps make sense of the next experience.

The shift in my intuition is real. Whether we can turn it into a working mechanism is still an open research question.
