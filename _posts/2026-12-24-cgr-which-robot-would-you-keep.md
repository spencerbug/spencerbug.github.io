---
layout: post
title: "CGR 2 — Which Robot Would You Keep?"
date: 2026-12-24 22:00:00 -0600
permalink: /blog/cgr-which-robot-would-you-keep/
cgr_part: 2
description: "Only fit 09 learned the two-lamp task in its group. What did those 5,256 weights give a robot before its first lesson?"
---

*Computational Genome Research · Second essay · Expanded December 25, 2026*

I have two copies of a little neural network. One gets every button press right on a test. The other gets 51% right, about what you’d expect from flipping a coin. If you wanted to build the next generation of robots, which copy would you keep?

They're the same network at two points in its life. The second copy is what it looked like **before its first lesson**.

I saved both. The one I chose as the ancestor for the next experiments was the one that could barely guess. I called it **Seed 0**.

In [the first essay]({{ '/blog/cgr-how-many-bits-to-build-a-learner/' | relative_url }}) one machine discovered that switch C controlled its lock. It passed a two-bit hint to the next machine. *Watch C.* I wrote the rule to pass on the letter because I knew the same letter mattered at every door. The machine had to discover which one. What if a useful hint could be buried in the starting weights of a neural network, before anyone knew how to put it into words?

That's what I'm looking for in a *computational genome*. **How much can a robot learn over its lifetime for each bit it inherits at birth?** I want the smallest starting program that lets experience make the robot a better learner. A useful test would ask how quickly it can pick up a new skill, keep earlier ones and correct a belief when the world changes. This experiment gave me a candidate starting point and a way to investigate it.

## What does a robot remember about a press?

The first attempt went badly. I gave a simulated robot a memory of button presses on trays of parts. I wanted practice on earlier trays to help it work out what would happen to an untouched part on a new tray. Its predictions improved during training. With enough evidence to work out the correct button, it still [chose correctly 33.37% of the time]({{ '/research/cgr-experiment-4/' | relative_url }}#how-we-got-here). There were three buttons.

When I trained the robot directly to recall outcomes it had seen, it could do that perfectly for familiar symbols. That gave me a smaller question. Could it use a remembered change to decide what to do when the starting picture was different?

Imagine two panels with different markings. Each has two lamps and two buttons. Each lamp has its own button, which flips it on or off. The simulator picks the wiring afresh for each panel in every job. The robot watches each button being pressed once on each panel, from independently chosen starting conditions. That's four memories.

Suppose the left button turned on lamp two. Now lamp two is already on, and the goal is to turn it off. The demonstration of the correct button shows exactly the opposite change. How could the robot use it?

## Inside the memory reader

The robot gets a list of sensor values describing the panel mark, lamps, background and some irrelevant variation. One small neural network, the **encoder**, turns each view into 16 numbers. I'll call that description **z**. The same encoder reads the remembered views, the present view and the goal.

For each demonstration, the robot subtracts the *before* description from the *after* description. That gives 16 differences, **Δz**. It keeps the starting description, the button pressed and that change together. It can ask a question in the same terms by pairing the current description with the change needed to reach the goal.

Two parts of the network learn to compare the question with each memory.

1. **Where did this happen?** Compare the two starting descriptions. The same button on the other panel might do something entirely different.
2. **What happened there?** Compare each start together with its change. A light going on and the same light going off can move the numbers in opposite directions. The network has to learn what those two events have in common. Subtraction alone won't tell it.

Add the two scores for each memory. Now bring in the recorded buttons. Each memory casts a vote for its button, with a better match getting a bigger vote. Suppose the two votes for left are worth five points and half a point. The two votes for right are worth three apiece. The robot presses right, even though its favorite memory voted left.

That distinction mattered. Sharing an encoder between memories and requests [improved retrieval by 17 percentage points]({{ '/research/cgr-experiment-4/' | relative_url }}#the-one-run-that-worked) on new problems with Δz. Button accuracy moved by less than a hundredth of a point. As training progressed, most of the shared-encoder robots [got better at finding the right panel]({{ '/research/cgr-experiment-4/' | relative_url }}#reading-a-signal-and-using-it) and still struggled to distinguish its lamps.

**How does it learn the comparisons?** The simulator supplies a correct button during training. The robot also gets a second exercise. Pick a random button and try to predict what pressing it will do.

For that exercise a prediction network combines the current description, the button and an average of the memories for that button, giving more weight to similar starting views. The simulator shows the outcome. The network gets graded on how closely it predicted the 16 numbers the encoder produces for that view. This is the idea I kept from a joint embedding predictive architecture, or JEPA. Both errors help train the encoder. The robot gets no label telling it which memory should win, and it can choose a button at test without running the predictor.

Training adjusts the weights after each batch of 64 jobs. Each job's memories disappear. At test time the weights stay fixed and the robot gets new demonstrations. The wiring belongs to the job. What can persist in the weights is a way to read evidence about wiring.

[Layer sizes, scoring and the two training signals]({{ '/research/cgr-experiment-4/' | relative_url }}#inside-the-reader)

## The exception was fit 09

In Experiment 4D I trained twelve copies of that shared-encoder, Δz model from different starting weights and on different lessons. A *fit* is one training run. I tested each on 256 families of questions with unfamiliar markings and backgrounds. To complete a family it had to get every press right for both panels, every wiring and both presentation orders.

**Only fit 09 passed in this group.** It completed 255 of the 256 families. The version with separate encoders passed on that same run, too. That gave me one exceptional training history to investigate. Across all twelve, I couldn't establish a general benefit from spelling out the change as Δz.

It could have been a particularly good sequence of lessons. It could have been the numbers it started with. Or those numbers and those lessons might work only together. So I rewound fit 09 to training step zero and separated the two.

In [Experiment 4E]({{ '/research/cgr-experiment-4/' | relative_url }}#weights-or-lessons) I ran each comparison twelve times. Each new training run got 49,152 simulated jobs. To pass, the robot had to choose the correct button at least 95% of the time and meet [three other requirements]({{ '/research/cgr-experiment-4/' | relative_url }}#the-one-run-that-worked) for retrieval, improvement and complete families.

| Starting weights | Lessons | Runs passing |
|---|---|---:|
| Fresh | Fresh | 1 of 12 |
| Fresh | Fit 09’s | 1 of 12 |
| **Fit 09’s** | **Fresh** | **12 of 12** |

The same fresh initialization accounted for the single success in each of the first two rows. Yet every time I started with 09's weights, a fresh education worked.

**I could pass on the ability to learn this task by copying the network from before it learned it.**

That finding is narrower than it sounds. I picked 09 because I'd already seen it succeed. Twelve new lesson sequences tell me something about that one start. They don't tell me how to make another one.

## Where in the network was the advantage?

I tried keeping just the encoder's initial weights and redrawing everything else. Two of twelve passed. Keeping everything *except* the encoder gave zero. That's a reason to investigate how the parts fit together. It doesn't identify any particular weight as essential.

Even keeping every number from 09 gave **zero of twelve** when I fed the network the start and end descriptions instead of the start and Δz. You can recover the end by adding the change to the start. Both versions have the same information. The same weights do a different computation on those two inputs. This also changes what the prediction network receives, so I can't give subtraction alone the credit.

Here's what happened when I [replayed the original fit on a fresh test]({{ '/research/cgr-experiment-4/' | relative_url }}#reading-a-signal-and-using-it). These are the two copies from the opening, with two intermediate snapshots.

| Training rounds | Correct button | Changed lamp readable from Δz |
|---|---:|---:|
| 0 | 51.37% | 95.73% |
| 32 | 69.87% | 97.71% |
| 64 | 94.38% | 98.19% |
| 768 | 100% | 98.80% |

The last column comes from a separate program I trained with labels naming the lamp that changed. The robot never got those labels. The program could read the lamp from the untrained network's Δz surprisingly well.

That looked like a clue until I tried it on the other eleven starts. **Ten of them already scored at least 90% on that readout before training.** Whatever made 09 special, simply having that information available at birth was a poor way to recognize it.

## How many bits did I keep?

[Seed 0]({{ '/research/cgr-experiment-4/' | relative_url }}#the-inheritance-budget) is the complete set of **5,256 untrained values** from fit 09's shared reader. The raw file costs **168,192 bits** at 32 bits per value. It contains no practiced wiring, optimizer history or saved demonstrations.

There's a much shorter way to specify those exact values on my machine. Give the original program the random seed **497109**. With the same generator, construction order and software, it rebuilds all 18 arrays exactly. “Seed 0” is my name for the ancestor. 497109 is the number that recreates it.

The catch is that the unsuccessful starts have short descriptions too. And the robot needs the program that turns a number into a learner. If I charge only for the number, I can hide most of the inheritance in the machinery that reads it.

I haven't measured intelligence per inherited bit yet. For instance, how many lessons would an extra thousand inherited bits save on an unfamiliar skill, with the same computing budget and the same requirements to retain and correct old knowledge? Could a shorter recipe reliably produce the same capacity to learn? I can now say what I'd want it to preserve.

## What happened to Seed 0 on a third lamp?

First I checked whether the robot actually needed the memories. I changed just two demonstrations so the buttons on one panel now had the opposite jobs. The goal stayed put. All twelve retrained copies from 09 [changed their answers on that panel and kept the other panel's answers right]({{ '/research/cgr-experiment-4/' | relative_url }}#weights-or-lessons).

But there's a shortcut. **Did lamp one change? If it didn't, it must have been lamp two.** When I asked the trained original for an impossible goal, to press a button and leave both lamps alone, it chose the button for lamp two every time. That's consistent with the shortcut. An arbitrary preference on impossible requests could also explain it.

A third lamp lets us test the limit of that strategy. Now if lamp one stays put, which of the other two changed?

I added 32 weights to let the encoder see another lamp and 32 to let the predictor take another button. The reader could still use the old inputs. It now got six demonstrations on three-lamp jobs.

In [4F and 4G]({{ '/research/cgr-experiment-4/' | relative_url }}#how-we-got-here), I asked what would survive a change of task. After training on two lamps, **none of twelve** passed three immediately. After practice on three, ten passed. All twelve kept two. They could still solve newly wired two-lamp jobs from fresh memories.

The optimizer keeps a running history of how to adjust the weights. Did I need to copy that too? I trained 60 new students on two lamps, copied each and erased that history in one copy. Keeping the history gave 55 successes on both tasks. Erasing it preserved all 55 and added two. The **learned two-lamp weights** carried the advantage. Whether erasing helped is still open.

Starting directly on three from the **untrained child** gave just eight three-lamp successes in 60. All three groups got the same three-lamp lessons. The first two had the additional two-lamp education.

The same inheritance could still lead to very different students. I trained 96 copies on different two-lamp histories, then gave each four chances to learn three. Eighty-two succeeded every time. Four failed every time. Ten did both. And for seven of forty difficult starts in a later study, changing just the first 32 rounds on three lamps [changed the outcome under both endings we tried]({{ '/research/cgr-experiment-4/' | relative_url }}#how-we-got-here). That showed a rescue was possible. How common it was remained uncertain.

**Once the starting weights are fixed, can the robot use its own memories to tell which early experiences are helping?**

In [4J]({{ '/research/cgr-experiment-4/' | relative_url }}#how-we-got-here) I let a robot try two beginnings and choose which one to finish. In 72 starts, the choice made a difference only eight times. The rule got all eight right. Even that perfect score left too much uncertainty about whether choosing paid for the extra practice. I kept the rule and tried it on a larger, fresh sample.

## Which copy would you bet on?

An earlier clue told me which memories to watch. In [4H]({{ '/research/cgr-experiment-4/' | relative_url }}#how-we-got-here), all 37 failed copies handled lamp one perfectly on the original test. When I asked for lamp two and then lamp three from the same starting view, they favored the same memory almost 99% of the time. One demonstration can't be right for both requests. Different choices could both be wrong, but I had a possible warning sign.

Here's one bet from [4K]({{ '/research/cgr-experiment-4/' | relative_url }}#the-tied-score). I copied a robot that had learned two lamps into A and B and gave them different first lessons with three. After 32 rounds I recorded a choice based on a separate quiz. Then I tested them. They tied at **68.82%** correct buttons. I picked this example for the essay afterward because of that tie.

On the quiz, I had compared the memories each copy favored for lamps two and three on 512 panels.

- **Copy A** reached for the same memory, or had a tie for first place, on **450** pairs.
- **Copy B** did that on **437** pairs.

Would you spend the rest of your budget on a difference of thirteen pairs?

Before training either copy, I'd written a rule to keep the one that confused the requests less often. It picked B without seeing the answer key.

Here’s how often each copy pressed the correct button on the original test as both got the same remaining lessons.

| Training rounds | Copy A | Copy B |
|---|---:|---:|
| 32 | 68.82% | 68.82% |
| 128 | 66.61% | 99.87% |
| 768 | 66.48% | 100% |

I also used the quiz answer key to choose by button accuracy on all three lamps. That rule picked B too, by 69.33% to 68.09%. Both choices were on record before I measured the tie. Only the memory choice could dispense with those quiz answers.

## Was choosing worth 32 rounds?

The tied pair was one of 240 deliberately difficult starts. In 121 starts either copy would have passed. In 90 neither did. That left **29 choices that mattered. The memory rule picked the winner all 29 times.** So did the quiz score with the answer key. With only 29 chances to get it wrong, I wouldn't count on a perfect record next time.

I went looking for tough cases to give the choice a chance to matter. Here's how I made each pair.

1. Give eight robots the same [untrained weights of the Seed 0 child]({{ '/research/cgr-experiment-4/' | relative_url }}#what-a-start-contains). Train them on different two-lamp lessons.
2. Use the answer key on a three-lamp screening test to find the lowest scorer.
3. Copy that trained robot twice to make A and B.

**After screening, I had 800 rounds to spend on three lamps.** Each round used 64 freshly wired jobs. I could give all 800 rounds to one robot. Or I could spend 32 on A, 32 on B and 736 on my pick. That robot would get 768 rounds in all.

Did losing those 32 rounds hurt? I checked by giving both copies the extra rounds. No outcome changed from pass to fail or vice versa. So a random pick would get the 121 sure wins plus half the 29 on average. Trying both and choosing got all 29, raising [success from 56.46% to 62.50%]({{ '/research/cgr-experiment-4/' | relative_url }}#paying-for-a-second-beginning). The second copy still cost extra storage and testing.

A pass required success on two independent three-lamp tests while keeping the old two-lamp skill. Was the test stacked in favor of the memory rule? It did require the right memory to win outright at least 90% of the time, among [other requirements]({{ '/research/cgr-experiment-4/' | relative_url }}#what-counted-as-success). But when I went back and [required only 95% correct buttons on both tests]({{ '/research/cgr-experiment-4/' | relative_url }}#paying-for-a-second-beginning), every pass and failure stayed the same.

I kept thinking about the **90 starts where neither copy passed**. Could I give the chooser a better pair to pick from?

## Let the first copy choose a lesson

In [4L]({{ '/research/cgr-experiment-4/' | relative_url }}#changing-the-early-lessons) I tried something different on **240 fresh starts**. My hunch was that a close contest between two memories might point to something worth practicing. I paused A after 32 rounds and let it help choose B's first 32 rounds of practice.

Here's [one real lesson]({{ '/research/cgr-experiment-4/' | relative_url }}#changing-the-early-lessons). The simulator had picked lamp two for B. I let A preview all three requests. Lamp two and lamp three both brought up memory number five.

For lamp two, that memory led the runner-up by 0.058 points. For lamp three, its lead was just 0.049. **I gave B lamp three.** That's where A had more trouble deciding between its two favorite memories.

I wrote the rule to look for requests that shared a top memory and pick the one with the narrowest lead. With no such pair I kept the ordinary random request. The simulator gave B the correct button for just one request either way.

## Who makes the best partner?

I paired each A with four versions of B. All four got the same jobs. Only the request and its answer could change. One B got ordinary practice. One got lessons directed by A. I shuffled A’s assignments among similar jobs for a third B, keeping the mix of lessons. The fourth practiced only lamps two and three.

As before, the memory rule picked between A and each B at round 32. I finished training every copy to see what I could have gained or lost. Whenever just one copy passed, the chooser had picked it.

**A passed 146 times.** That leaves 94 starts where A needed help. The last column counts how often B passed on those starts. The pair's score counts only the copy chosen for each start.

| B’s first 32 rounds | B alone | Pair | B saved |
|---|---:|---:|---:|
| Ordinary | 140 | 157 | 11 |
| Directed | 161 | 197 | 51 |
| Shuffled | 176 | 198 | 52 |
| Lamps 2 and 3 | 188 | 192 | 46 |

Directed practice raised the pair’s successes from **157 to 197**. B picked up 40 more of the cases A missed. Sometimes B passed with ordinary practice and failed with directed practice. [A passed every time that happened]({{ '/research/cgr-experiment-4/' | relative_url }}#changing-the-early-lessons).

Practicing just two lamps gave B the best solo score. Yet it saved only 46 starts to the directed copy’s 51. More of its successes overlapped with A's.

**A good partner can learn where the other robot struggles.**

What about 197 versus 198? Directed practice beat shuffling on eight starts and lost on nine. Almost 94% of the time A confused requests, the only pair involved was lamps two and three. Shuffling usually left B practicing one of the troublesome requests anyway.

To direct practice, A had to score 6,144 extra requests per start. Focusing on two lamps skipped those searches. I can't yet tell whether tailoring each lesson was worth that extra work.

## The missing press

I'd still keep the untrained copy of fit 09 as an ancestor. It gave me a way to ask what a learner can bring to its first lesson. The later studies showed how much still depends on the education it gets. I wrote the rules for choosing a student and directing practice. The robot hasn't learned those rules for itself.

Even a successful reader has a blind spot. Give it two conflicting sets of demonstrations and reverse their order. The votes stay the same even when the most recent evidence now says to do the opposite. Preserving an old skill and knowing which particular memories to correct are different problems.

Every ordinary lamp problem so far could be solved with a single press. Somewhere in memory was a demonstration of the right one.

For Experiment 5 I want to show the robot the individual presses and see if it can work out the sequence. Imagine that lamp three's button works only while lamp two is on. Once lit, lamp three stays on until you toggle it again. Both are off. You want just lamp three lit. In two isolated demonstrations you saw the same button fail with both lamps off and work with lamp two already on. You've also seen which button toggles lamp two. You've never seen anyone solve this problem.

Now imagine changing which lamp has to be on first, or rewiring the buttons. A robot that always repeats the same three presses would get stuck.

Can the robot piece together those memories and turn on the very lamp it needs to leave off?
