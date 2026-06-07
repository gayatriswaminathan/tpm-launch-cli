# Green on top. Red inside. The status that kills projects.

Every team has a status that looks green on the dashboard and is on fire underneath. Program managers have a name for it: watermelon. Green rind, red flesh. The report says on track. The work says run.

The reason watermelon status survives is simple and human. A green label is a belief, and nobody likes updating a belief that's comfortable. The slip is small, then it's polite, then it's a surprise.

I spent two days building an AI tool to catch it.

I didn't ship the tool. And the most useful thing I learned was that "I didn't ship it" is the wrong way to score what happened.

In poker there's a word for judging a decision by how it turned out: resulting. Win on a reckless call and you'll call recklessly again. The outcome lies to you about the decision.

So before I call it two wasted days, I have to separate the two things everyone tangles: the quality of the outcome, and the quality of the bets.

The outcome was bad. Nothing shipped.

The bets were a mix. And the mix is the whole story.

Some bets were just bad, and they would have looked bad before I knew the result.

I built the pretty 80%, a clean front end and a model call, and skipped the 20% that was the actual job: wiring them together. I bet on the visible part over the load bearing part. That's a bad bet the moment you place it, not just when it lands.

A polished demo is not a product. A website is not a moat. "I built an app" is not a signal. The signal always hides in the part that's hard to fake.

And I had a roomful of expert reviewers the whole time, and I only called them at the end, to perform the autopsy, instead of at each fork, to price the bet. A review is resulting. A premortem is deciding.

Here's the part that's almost too neat to admit.

Watermelon status is a failure to update. The label stays green because no one revises it against the evidence underneath.

That was my own progress. Polished screens. A real engine. Motion everywhere. And not one piece connected to another. I was reporting green to myself.

The tool I was building to catch self deception was a thing I was deceiving myself about.

Then I made the one decision I'm proud of. I quit.

Quitting is underrated. The most expensive thing you can do with a losing hand is keep feeding it because you've already paid in. I stopped, kept the single piece with real value, and walked from the rest.

What I kept wasn't the product. It was the measurement.

Not "an AI that catches watermelon status," but the honest question: how well can it actually do this, against dumb rules, and where does it fail? A small eval. Labeled boards, a rules baseline, a model, a scorecard.

A demo lets you keep believing. An eval makes you update.

The numbers said something the demo never would have.

Plain rules, no AI, catch every structural watermelon perfectly: the overdue task, the "Done" parent sitting on an unstarted child. They miss exactly one thing: the board that looks green and whose only tell is a buried comment, blocked, no ETA. A rule can't read that.

The model catches that one case. And nearly everywhere else, it cries wolf.

So the answer isn't the model instead of rules. It's both, with the model scoped to the one place rules go blind. The skill isn't "I used AI." It's knowing the odds well enough to know when not to.

Score it on the outcome and it's two days wasted.

Score it on the decisions and it's honest: a couple of bad bets I can name and stop making, one good quit, and a sharper, measured read on where an LLM earns its cost.

A demo asks you to believe. An eval makes you look. I'll be cutting every watermelon open from now on.

The eval is public, rules vs LLM with the numbers: github.com/gayatriswaminathan/watermelon-eval
