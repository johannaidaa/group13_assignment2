# Karin Olsson's Diary

## 4/12-26
First meeting with the group. We set up the repository and started with phase 1.

## 9/12-26
Finished phase 1 and moved on to phase 2.

## 10/12-26
We discussed how to divide the tests. I will write the tests for the scoring categories in tests/test_scoring_category.py.

## 15/12-26
Wrote tests for the first seven scoring categories. I noticed that "One pair" chooses the lower pair instead of the higher pair when we have two different pairs. I changed the test to match the current behaviour and added a comment about it because we need to fix the bug later.

## 16/12-26
Finished the remaining scoring category tests and opened a pull request. The review led to a discussion about "Two pairs": we need a test that checks whether the two pairs contain different numbers. At the moment, the game gives points even when both pairs have the same face, but it should give zero points. We noticed the same issue in another test and will fix this later.

We also started phase 3, splitting the code in three parts.

## 17/12-26
We continued splitting the code in 3 parts.

## 22/12-26
Finished splitting the code in three parts. We also decided who is responsible for each part.

| Member    | Part         |
| --------- | ------------ |
| _Anton_   | _app.py_     |
| _Da Jing_ | _scoring.py_ |
| _Karin_   | _game.py_    |
| _Johanna_ | _game.py_    |

## 28/12-26
Johanna and I agreed that I will work on the dice and turns in game.py, and she will work on the scorecard. I opened a pull request for my changes.

I changed Game so I can control the dice in tests, while the game still rolls randomly during normal play. I added tests for this.