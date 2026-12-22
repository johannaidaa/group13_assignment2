# Assignment 2: _the name of your group_

<!--
The group's report: 1–2 pages, in your own words. Keep the headings, and replace each comment with your text.
Write as you go: notes from each phase are much easier to turn into a report than memory. PLAYBOOK.md says what
each phase asks you to note down.
-->

| Member    | Part         |
| --------- | ------------ |
| _Anton_   | _app.py_     |
| _Da Jing_ | _scoring.py_ |
| _Karin_   | _game.py_    |
| _Johanna_ | _game.py_    |

## What we found

<!--
Phase 1. The code as you got it: the four layers (scoring, dice, state, user interface) and where in the code each
one is, the smells you found (by name, with the line), what makes the code hard to test, and
the bugs you found by playing and by reading.
-->

The smells:

- Variables cannot
- All of the functions and classes are in
- d = dice, h = hold, r = rolls, sc = scoring.

The layers:

- Multiple classes within the same file. Better approach and less overwhelming if it is divided in multiple class files.
- action_roll(self), the rolls.
- old_bonus(self), is not being called yet.
- action_score(self),
- calc(self, c, d), assuming that scoring means the calculations
- action_hold(self, i), holds the die.
- action_score(self), does three different things: it interacts with the scoreboard when the turn is finished, creates a new turn (creates the die and is also checking the turn).
- cats, faces, EndScreen(ModalScreen)-class, compose(self), on_mount(self) and more are part of an user interface.

Bugs found by playing:

- You do not get additional 50 points when getting exactly 63 points on the upper section.

Why makes the code hard to test?

-

## How we worked

<!--
Phases 2–4, in short: the characterisation tests, how you split the code into three parts and what the boundaries
between them are (the names of the functions and the data they pass), and what each of you did with your part.
Refer to commits where it helps. Say which bugs you fixed, and how the test came first.
-->

### Characterisation Tests

The characterisation tests were split up into multiple test-files; rolling and holding, each scoring category, the messages when a move is refused, the bonus and when the whole game ends and an end screen displays. Each group member wrote test accordingly to each task, while one group member wrote two of the tasks (bonus and endscreen).

### Split the code in three parts

According to the playbook.md, we split the code in app.py into three parts; app, scoring and game. The app.py has only the user interface business logic. The game.py has only the actual game's logic and state whereas the scoring.py will only contain the arithmetical operations. We did it as a group.

The action_score() function in app.py had too many responsibilities, leading us to seperate the logic first and then divide the logic into smaller pieces in game.py. This way it is easier to maintain what each function actually do.

### Improve your part

The parts are seperated into three:

- app.py - Anton
- scoring.py - Da Jing
- game.py - Johanna
- game.py - Karin

## The numbers before and after

<!--
Phase 6. The measurements at the tags before and after (and extra, if you did phase 7), in a table: cyclomatic and
cognitive complexity (the average, and the worst function), maintainability index, lines of code, number of
functions, number of tests and coverage. Say how to repeat them: the tags and the command. Then say what the numbers
show, and what they do not.
-->

| Measure | `before` | `after` |
| ------- | -------- | ------- |
|         |          |         |

## The new feature

<!-- Phase 5. What it does, why you chose it, and how TDD went: the first test, and what the tests drove. -->

## Extra improvement (optional)

<!--
Phase 7, if you did it. What you changed to improve the metrics further, the numbers at the tag extra, and whether
the code got better or only the numbers did. Delete this section if you did not do phase 7.
-->

## What we take with us

<!-- What you learned as a group: what worked, what you would do differently, and what surprised you. -->
