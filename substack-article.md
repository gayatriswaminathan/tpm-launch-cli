# Why a TPM is shipping a CLI instead of slides

I spent years building beautiful status slides that were confidently wrong.

You know the ones. Green, yellow, red. A timeline that looks reassuring. A risks section with three bullets I wrote from memory the night before. Everyone nods. The slide goes in the deck. And two weeks later the thing that actually slipped was never on it, because it was hiding in the backlog where no slide could see it.

So I stopped, opened a terminal, and pointed a small command line tool at the one place the truth actually lives. Our messy Jira backlog.

This is the story of that tool, why I built it the way I did, and what it found.

## The day that made me do it

A TPM's day is a stream of the same questions. They come from leadership, from standup, from my own head, and every one of them means digging through Jira by hand.

Are we still on track for the date. What is actually blocking us right now. Who is overloaded. What slipped this week. Is anything critical sitting there with no owner. Can you send me a status by end of day.

None of these are hard questions. They just take time, and they take it every single day, and the answers are stale the moment I finish writing them. The information is all there in Jira. It is simply scattered across two dozen tickets, and no human joins it up while also doing the actual job.

## The three ways I tried to answer

There are really only three ways a TPM answers these today.

The first is the common one. You export the board to a spreadsheet, paste it into ChatGPT or Claude, and ask what is at risk. I did this for a while. It is stale the instant you export. The model is eyeballing a flat table, so it cannot reliably trace how tickets chain together, which is the one thing I most need. Ask it twice and you get two different answers. A big board blows past its context limit. And nothing it tells you traces back to a real ticket, so I cannot defend a single claim from it in a review.

The second is the power user move. You write a script. I tried that too. The problem is that every new question becomes new code, it snaps the moment someone changes a Jira field, and it is glued to the one program I wrote it for. I had quietly become the maintainer of a fragile tool instead of the person running the program.

The third is the one I landed on, and the reason for this whole piece. I built a proper command line tool that reads the backlog into a small private copy on my own machine, and answers the same question the same way every time. Same answer twice. Fresh after a quick sync. Every claim traces to a ticket. It works on any program, not just the one I happened to write it for. My AI assistant can call it too, so it works from real numbers instead of guessing. And, the part I care about most, it tells me how much of my data it could actually use.

## What it is, in plain words

It is built from three boring, proven pieces, and that is the point.

A CLI is just a program you run by typing one short command instead of clicking around an app. SQLite is a tiny database that lives as a single file on my own machine, the same kind already running quietly inside my phone and my browser. Python is the language I wrote it in, and it comes already installed on every Mac.

The flow is three steps. It reads Jira once into the local copy. Every question after that runs off that copy, fast and offline. And because the whole backlog now sits in one place, it can follow a chain of blockers the live board can never show me in a single view.

That last part is the trick. A board shows me what each ticket is. The local copy lets me ask what they mean together.

## What it found

I ran it on a real program. Here is what one run surfaced, and I had missed most of it.

One ticket was quietly blocking twenty one of the other twenty two. A schema ticket that nearly everything chained to, sitting in code review for nine days, looking like just another in progress card on the board. That was the single most valuable thing to unblock, and I had not seen it.

One engineer was holding about three times a healthy load and owned the core of the build. If he took leave, the launch took leave with him.

Two security reviews that every launch needs had no owner at all. The kind of thing that surfaces at the very last review, when it is too late.

At the current pace, the date was about a month off. Not pessimism, just arithmetic on the work that was left.

And then it wrote the weekly status for me, with every claim linked to the ticket behind it. The send me a status by end of day, done in seconds.

## The part I am proudest of

Here is what I refuse to do. I refuse to ship a tool that pretends to be certain when the data underneath it is messy, because a confidently wrong no go is worse than no tool at all.

Real backlogs are a mess. Unowned often means owned in a Slack thread. Blockers live in comments, not links. So every read this tool produces comes with its own coverage. Based on nineteen of twenty four tickets with linked dependencies and twenty one with owners. Confidence medium. Here is what was left out and why.

That single habit is the difference between a number I get ambushed by in a review and a number I can defend, because I already know where it is blind. The go or no go is never the tool making the call. It flags, I decide, and it shows me exactly what would flip each check to a yes.

## Why I think every PM should do something like this

I do not think the tool made me a better TPM. It just gave me back the hours I was spending proving what I already suspected, and the honesty to know when I was guessing.

But there is a bigger reason I am writing this. The gap between product people who build with these tools and those who only talk about them is going to get very wide, very fast. You do not need to become an engineer. You need to understand how the work actually flows well enough to point a tool at it. Building this taught me more about my own program than a quarter of status meetings did.

So that is why a TPM is shipping a CLI instead of slides. The slides made me look in control. The CLI actually made me earlier.

If you want to see it, the whole thing runs in about two minutes, and I am happy to share it.
