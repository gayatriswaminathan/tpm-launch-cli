# Watermelon-green: a story about resulting

Program managers have a name for the worst kind of status report: watermelon. Green on the outside, red on the inside. The dashboard says on track. The underlying work says otherwise.

I want to tell you about two days I spent trying to build an AI tool to catch watermelon status — and about why "I didn't ship it" is the wrong way to judge what happened.

## Don't result

In poker we have a word: *resulting*. It's the mistake of judging a decision by how it turned out instead of by whether it was a good decision when you made it. Win a hand on a bad call and you'll make that bad call again. Lose a hand on a good call and you'll abandon a good habit.

So before I tell you it was two wasted days, let me separate the two things that always get tangled: the quality of the outcome, and the quality of the decisions.

The outcome was bad. Nothing shipped.

The decisions were a mix — and the mix is where the learning is.

## The bad bets

A few decisions were genuinely bad, and they'd have looked bad *before* I knew the result:

I built the polished 80% — a front end, a model call — and skipped the 20% that was the actual job: wiring them together. I bet on the visible part over the load-bearing part. That's a bad bet at the moment you place it, regardless of how it lands.

I demoed on my own data and let that quietly become the product in my head. I stopped asking the question that matters under uncertainty: *what does a stranger actually do with this?*

And I had a team of expert reviewers the whole time, and I only asked them at the end — to autopsy the result — instead of at each fork, to price the bet before I made it. A review is resulting. A pre-mortem is deciding.

## The watermelon was me

Here's the part that's almost too neat. Watermelon status is a failure to *update* — the label stays green because nobody revises it against the evidence underneath.

That was my own progress. It looked green. Polished screens, a working engine, motion everywhere. I didn't update the label against the fact that none of it connected. I was reporting green to myself.

The tool I was building to catch self-deception was, itself, a thing I was deceiving myself about.

## The good bet was quitting

Then I made the decision I'm actually proud of: I quit the app.

Quitting has a terrible reputation, and it shouldn't. The most expensive thing you can do with a losing position is keep feeding it because you've already paid in. I stopped, took the one piece with real value, and walked away from the rest.

What I kept wasn't the product. It was the *measurement*.

Instead of "an AI that detects watermelon status," I built the honest question: how well can it actually do this, compared to dumb rules, and where does it fail? A small eval — labeled boards, a rules baseline, a model, a scorecard.

A demo lets you keep believing. An eval forces you to update.

## What the bet paid out

The eval told me something I wouldn't have believed from the demo:

Rules — simple, deterministic, no AI — catch every *structural* watermelon perfectly: the overdue item, the "Done" parent over an unstarted child. They miss exactly one thing: the board that's green except for a buried comment — "blocked, no ETA." A rule can't read that.

The model catches that one case. And almost everywhere else, it cries wolf — flagging trouble on a board that was honestly just unstarted.

So the answer isn't the model *instead of* rules. It's both, with the model scoped to the one place rules go blind. The skill on display isn't "I used AI." It's knowing the odds well enough to know when *not* to.

## The scoreboard

If I result on the outcome, this was two wasted days.

If I grade the decisions, it's more honest: a couple of bad bets I can name and stop making, one good quit, and a sharper read on where an LLM actually earns its cost — backed by numbers instead of a nice screen.

The point was never to feel busy. It was to make better bets next time. On that scoreboard, the two days paid out.
