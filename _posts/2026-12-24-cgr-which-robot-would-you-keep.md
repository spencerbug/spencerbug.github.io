---
layout: post
title: "CGR 2 — Which Robot Would You Keep?"
date: 2026-12-24 22:00:00 -0600
permalink: /blog/cgr-which-robot-would-you-keep/
cgr_part: 2
description: "Two copies of a robot got exactly the same score. Could the memories they reached for tell us which one would learn?"
---

*Computational Genome Research · Second essay*

Two copies of a robot take the same test. They get exactly the same number of questions right, **68.82%**. You have enough lessons left to finish training one of them. Which would you keep?

This happened in a simulation. By the time I measured that tie, I'd already recorded my pick. Then I got to do something a teacher rarely gets to do. I gave *both* robots the remaining lessons to see what I would have missed.

Here's the clue I used. Ask the robot two questions that need different answers. Watch which memory it reaches for each time.

## Six memories for one press

Imagine a panel with three lamps and three buttons. Each lamp has its own button that flips it on or off. The robot gets two such panels, each with a different marking. For each new job the simulator draws the wiring afresh for each panel. The robot watches each button being pressed once on each panel.

Each press leaves a memory of what the panel looked like before, which button moved and what the panel looked like afterward. Six memories in all. Now the robot sees a panel and a picture of how it should look. Which button will get it there?

Suppose the middle button turned on lamp two in a demonstration. This time lamp two is already on and we want it off. That press is still useful. The robot has to recognize the effect even though the pictures differ.

Nobody filters out the other panel's demonstrations. The robot learns to score all six memories for how well they match the situation and the change we want. Each memory casts a vote for the button in it. A better match gets a bigger vote. Imagine the strongest vote gives the left button five points. The other vote for left gives it half a point. Two votes worth three points each would put the middle button ahead.

During training the simulator tells the robot the correct button. The robot forgets all six presses at the end of the job. It adjusts how it scores matches after each batch of jobs. What it learns across jobs is *how to compare* a request with a memory. On a test job it has to choose without that feedback.

Now ask for lamp two, then go back to the same starting picture and ask for lamp three. Suppose the robot gives the very same memory the strongest vote both times. The other votes might still save it, but its favorite demonstration can't be right for both requests. Of course, it could pick two different memories and be wrong both times. I needed to see how training turned out.

## Which copy would you bet on?

Why those two lamps? In an [earlier experiment]({{ '/research/cgr-experiment-4/' | relative_url }}#how-we-got-here), 37 robots failed their final test despite handling lamp one perfectly. They favored the same memory for lamps two and three almost 99% of the time. I wanted to know whether I could spot that trouble early.

I copied one robot trained on two lamps into A and B and gave them different first lessons with three. After 32 rounds of training I gave them a quiz separate from the test where they tied. On each of 512 panels I compared the memories they favored for lamps two and three.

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

I [picked this example afterward]({{ '/research/cgr-experiment-4/' | relative_url }}#the-tied-score) because the early scores were identical. I also scored the quiz a second way. Use the answer key to pick whoever got more buttons right across the same 512 panels, all three lamps and many wiring arrangements. **That rule picked B too**, by 69.33% to 68.09%. I recorded the memory choice first, the quiz choice second, then measured the tie.

**The robot could still be failing while its memories gave a useful clue about what it would learn.**

## Was choosing worth 32 rounds?

The tied pair was one of 240 deliberately difficult starts. In 121 starts either copy would have passed. In 90 neither did. That left **29 choices that mattered. The memory rule picked the winner all 29 times.** So did the quiz score with the answer key. With only 29 chances to get it wrong, I wouldn't count on a perfect record next time.

I went looking for tough cases to give the choice a chance to matter. Here's how I made each pair.

1. Give eight robots the same [untrained starting weights]({{ '/research/cgr-experiment-4/' | relative_url }}#what-a-start-contains). Train them on different two-lamp lessons.
2. Use the answer key on a three-lamp screening test to find the lowest scorer.
3. Copy that trained robot twice to make A and B.

The [first essay]({{ '/blog/cgr-how-many-bits-to-build-a-learner/' | relative_url }}) asked what a learner could inherit. Those starting weights came from the very beginning of one unusually successful run. Reusing them with fresh lessons worked [twelve times out of twelve]({{ '/research/cgr-experiment-4/' | relative_url }}#how-we-got-here) on two lamps. Reusing the lessons with fresh weights worked once. I kept those weights and added a few more for a third lamp.

**After screening, I had 800 rounds to spend on three lamps.** Each round used 64 freshly wired jobs. I could give all 800 rounds to one robot. Or I could spend 32 on A, 32 on B and 736 on my pick. That robot would get 768 rounds in all.

Did losing those 32 rounds hurt? I checked by giving both copies the extra rounds. Nobody switched from passing to failing or vice versa. So a random pick would get the 121 sure wins plus half the 29 on average. Trying both and choosing got all 29, raising [success from 56.46% to 62.50%]({{ '/research/cgr-experiment-4/' | relative_url }}#paying-for-a-second-beginning). The second copy still cost extra storage and testing.

A pass required two three-lamp tests and keeping the old skill. Was the test stacked in favor of the memory rule? It did require the right memory to win outright at least 90% of the time, among [other requirements]({{ '/research/cgr-experiment-4/' | relative_url }}#what-counted-as-success). But when I went back and [required only 95% correct buttons on both tests]({{ '/research/cgr-experiment-4/' | relative_url }}#paying-for-a-second-beginning), every pass and failure stayed the same.

I kept thinking about the **90 starts where neither copy passed**. Could I give the chooser a better pair to pick from?

## Let the first copy choose a lesson

I tried something different on **240 fresh starts**. My hunch was that a close contest between two memories might point to something worth practicing. I paused A after 32 rounds and let it help choose B's first 32 rounds of practice.

Here's [one real lesson]({{ '/research/cgr-experiment-4/' | relative_url }}#changing-the-early-lessons). The simulator had picked lamp two for B. I let A preview all three requests. Lamp two and lamp three both brought up memory number five.

For lamp two, that memory led the runner-up by 0.058 points. For lamp three, its lead was just 0.049. **I gave B lamp three.** That's where A had more trouble deciding between its two favorite memories.

I wrote the rule to look for requests that shared a top memory and pick the one with the narrowest lead. With no such pair I kept the ordinary random request. The simulator gave B the correct button for just one request either way.

## Who makes the best partner?

I paired each A with four versions of B. All four got the same jobs. Only the request and its answer could change. One B got ordinary practice. One got lessons directed by A. I shuffled A’s assignments among similar jobs for a third B, keeping the mix of lessons. The fourth practiced only lamps two and three.

As before, the memory rule picked between A and each B at round 32. I finished training every copy to see what I could have gained or lost. Whenever just one copy passed, the chooser had picked it.

**A passed 146 times.** That leaves 94 starts where A needed help. The last column counts how often B passed on those starts.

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

Directing practice cost 6,144 extra requests to score per start to preview the possible requests. Focusing on two lamps skipped those searches. I can't yet tell whether tailoring each lesson was worth that extra work.

## The missing press

I'd still keep B in that opening tie. But I supplied the rule for what to count, and the simulator showed the robot every button it needed. Somewhere in those six memories was a demonstration of the right press.

For Experiment 5 I want to show the robot the individual presses and see if it can work out the sequence. Imagine that lamp three's button works only while lamp two is on. Once lit, lamp three stays on until you toggle it again. Both are off. You want just lamp three lit. In two isolated demonstrations you saw the same button fail with both lamps off and work with lamp two already on. You've also seen which button toggles lamp two. You've never seen anyone solve this problem.

Now imagine changing which lamp has to be on first, or rewiring the buttons. A robot that always repeats the same three presses would get stuck.

Can the robot piece together those memories and turn on the very lamp it needs to leave off?
