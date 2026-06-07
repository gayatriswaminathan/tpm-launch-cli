Program managers have a word for the worst status: watermelon. 🍉

Green on the outside. Red on the inside.

The dashboard says 🟢 on track. Underneath: a dependency with no owner, a date that already slipped, an epic marked further along than the work beneath it. Everyone nods at the green. Nobody catches the red until it's a fire.

I spent two days trying to build an AI tool that catches watermelon status from a Jira board automatically.

I didn't ship it. Here's the honest autopsy, because the lessons beat the launch:

→ I built the easy 80% (a slick UI, a model call) and skipped the 20% that was the actual job: wiring it together. The thing I could open looked done and was hollow. My own progress was watermelon green.

→ A website is not a moat. Wrapping a model in nice CSS showcases nothing. "I built an app" is not a signal.

→ I demoed on my own data and forgot it was meant for someone else.

→ I brought my expert reviewers to the funeral, not to every fork. Used late, they wrote a brutal teardown. Used early, they'd have prevented it.

→ Time was the budget. Two days to nothing shipped is the one unacceptable outcome, no matter how much got "done."

So I threw the app away and kept the only part with substance: an eval.

Not "an AI that detects watermelon status," but: how well can it, against dumb rules, and where does it fail?

The result was sharper than a working app:

• Rules are perfectly precise but blind. They catch every structural lie and completely miss the green status whose only tell is a buried comment ("blocked, no ETA").

• The LLM's entire edge was that one case. Everywhere else it cried wolf, even inventing a problem on a board that was honestly just unstarted.

• The answer isn't "LLM replaces rules." It's a hybrid, and the real skill is knowing when NOT to reach for the model.

A demo hides weakness. An eval names it.

I didn't get the product. I got a sharper idea, an honest eval with real numbers, and five mistakes I won't repeat.

Full story: https://notesbygs.substack.com/p/green-on-top-red-inside-the-status

The eval is public, rules vs LLM with the numbers: https://github.com/gayatriswaminathan/watermelon-eval

What's your watermelon status story, the green that turned out red? 👇

#ProductManagement #TechnicalProgramManagement #AI #LLMs #Evals #BuildInPublic
