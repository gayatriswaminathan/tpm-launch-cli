# Green on top. Red inside. The status that kills projects.

Every team has a status that looks green on the dashboard and is on fire underneath. Program managers have a name for it: watermelon. Green rind, red flesh. The report says on track. The work says run.

I spent two days building an AI tool to catch it. I didn't ship the tool. And "I didn't ship it" turned out to be the wrong way to score what happened.

In poker there's a word for judging a decision by how it turned out: resulting. The outcome lies to you about the bet. So: the outcome was bad, nothing shipped. The bets were a mix, and the mix is the story.

The bad bets: I built the pretty 80%, a slick front end and a model call, and skipped the 20% that was the job, wiring them together. A polished demo is not a product. A website is not a moat. "I built an app" is not a signal.

Then the part too neat to admit. Watermelon status is a failure to update a comfortable belief against the evidence underneath. That was my own progress: polished, in motion, and not one piece connected. I was reporting green to myself.

So I made the one good bet. I quit. I kept the single piece with value and walked from the rest. Not the product, the measurement. Not "an AI that catches watermelon status," but: how well can it, against dumb rules, and where does it fail?

The numbers said what the demo never would. Plain rules catch every structural watermelon perfectly: the overdue task, the "Done" parent over an unstarted child. They miss one thing: the board that's green except for a buried comment, blocked, no ETA. The model catches that. And nearly everywhere else, it cries wolf.

So it's not the model instead of rules. It's both, with the model scoped to the one place rules go blind. The skill isn't "I used AI." It's knowing when not to.

A demo asks you to believe. An eval makes you look. I'll be cutting every watermelon open from now on.

The eval is public, rules vs LLM with the numbers: github.com/gayatriswaminathan/watermelon-eval
