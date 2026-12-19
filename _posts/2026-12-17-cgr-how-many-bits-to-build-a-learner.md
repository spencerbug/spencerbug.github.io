---
layout: post
title: "CGR 1 — What Can a Learner Inherit?"
date: 2026-12-17 23:40:00 -0600
permalink: /blog/cgr-how-many-bits-to-build-a-learner/
cgr_part: 1
description: "A newborn mouse, a whiff of vanilla, and a puzzle about how two bits can make one lesson enough."
---

*Computational Genome Research (CGR) · First essay*

How many bits does it take to build an intelligent learner? A bit is a choice between two possibilities, written as a 0 or a 1.

That question grew out of [my work on memory]({{ '/blog/soam-compression-and-composition/' | relative_url }}). I'm giving it a research project of its own, looking at both animals and machines. I want to start with one small piece of the problem. Can a learner inherit something useful even if it still has to guess its first answer?

## The first meal

A mother mouse licks her pups clean before they first feed. What could a pup learn in those few moments?

[Darren Logan and colleagues](https://www.sciencedirect.com/science/article/pii/S0960982212010068) studied newborn mice delivered by C-section so they could control that first contact. They gently stroked some pups with a clean brush. Others got a brush scented with vanillin, the familiar smell of vanilla.

<figure>
  <img src="{{ '/assets/figures/cgr-inheritance/first-brushing.jpg' | relative_url }}" width="1922" height="818" style="height: auto" alt="Illustration of two newborn mouse pups being gently brushed on the back. The brush on the left is clean. The one on the right carries the scent of vanillin.">
</figure>

The researchers then put vanillin on a mother's washed nipple and held each pup a centimeter away. In [two small groups of eight to fifteen pups each](https://ars.els-cdn.com/content/image/1-s2.0-S0960982212010068-gr2_lrg.jpg), about a quarter of the pups brushed without vanilla started suckling within two minutes. Every pup brushed with vanilla did.

**It was their first meal. For the pups brushed with vanilla, it was their second encounter with the smell.**

Both groups were brushed. Familiarity with the smell alone could explain the difference. We'd need a different comparison to know whether smelling vanilla *during* brushing mattered more than smelling it at another time.

What caught my attention was how easy it would be to miss the learning. If I'd started watching at the first meal, I'd have missed the brush.

## One lesson instead of three

Suppose a pup inherits a tendency to remember smells while its mother licks it. That would tell it *when* to learn, while experience supplies the particular smell. That's speculation. I made up a puzzle to see how much a hint about *what* to notice could help a learner.

Imagine a building where every door has four switches labeled A, B, C and D. The electrician tells us that the same letter controls the lock at every door. The other three switches do nothing. For each door, a separate secret coin toss decides whether up or down unlocks it.

I give two machines the same program. Each gets its own door. The job is to learn a rule that predicts whether the door will unlock for any switch positions. The machine can move any number of switches before checking the lock. Each check counts as one lesson.

Here's what the first machine does.

1. **All switches down.** The door unlocks. Whichever switch controls this door, down unlocks it.
2. **A and B up, C and D down.** Still unlocked. The working switch must be C or D.
3. **A, B and C up, D down.** The door locks. Only C moved this time, so C controls the lock.

Now the first machine passes one thing to the second machine before its first lesson. **Watch C.**

I wrote the program to send the letter because the electrician told me the letter stays the same. Sending the direction would be useless. The second door got its own fair coin toss.

With all four switches down, will the second door unlock? Even knowing to watch C, the second machine still has only a fifty-fifty chance of guessing correctly. But one check with all four switches down tells it everything it needs. If the door unlocks, C down means unlocked. If it stays locked, C up means unlocked.

<figure>
  <img src="{{ '/assets/figures/cgr-inheritance/door-circuits.svg' | relative_url }}" width="1200" height="560" style="height: auto" loading="lazy" alt="Only switch C is wired to each lock. With all four switches down on both panels, Door 1 is unlocked and Door 2 is locked.">
  <figcaption>The machines can’t see the wiring. In this example the two coin tosses came out differently, so putting all four switches down unlocks only the first door.</figcaption>
</figure>

**The hint didn't improve the first guess. It cut three lessons to one.**

## What did that hint cost?

Both machines already have the same code for the four letters. A is 00, B is 01, C is 10 and D is 11. The entire message was two bits, a one followed by a zero.

I call the whole package the *computational genome*. Here it includes the starting program, the code for reading the message, the electrician's tip that the letter stays the same, and the message itself. The two bits measure only what the first machine added from experience. The cost of building the learner is still an open question.

The electrician gave me the most useful fact about the building. That's the part I'd love to see a machine figure out for itself. Across many doors, which details keep changing and which are worth passing along?

In this building, “C down” describes one door. “Watch C” helps with every door. I wonder whether a newborn mouse gets a similarly useful hint. The smell could change from one mother to the next, and “pay attention now” could still work.
