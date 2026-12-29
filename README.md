# AI/ML Prolog Practicals

This repository contains simple Prolog and Python programs for AI and machine-learning practicals. The programs are written for learning and practical-exam purposes.

## Unit 1

1. **P1 Knowledge Base** - Stores student, course, and enrollment facts and supports related queries.
2. **P2 Arithmetic, Factorial, Fibonacci** - Demonstrates arithmetic operations and recursive numerical programs.
3. **P3 List Operations** - Implements append, reverse, member, and length operations.
4. **P4 Timetable** - Represents faculty, subjects, classrooms, and timetable information.
5. **P5 Student Performance** - Classifies students using marks, totals, averages, and pass criteria.
6. **P6 BFS** - Finds paths in an unweighted graph using breadth-first search.

## Unit 2

7. **P7 Greedy Best-First Search** - Searches a graph by selecting the node with the best heuristic value.
8. **P8 A* Search** - Searches a weighted graph using `f(n) = g(n) + h(n)`.
9. **P9 Hill Climbing** - Improves a state by repeatedly choosing a better neighboring value.
10. **P10 Simulated Annealing** - Uses temperature and acceptance probability to explore a solution space.
11. **P11 Map Coloring CSP** - Solves map coloring with three colors using constraints and backtracking.
12. **P12 N-Queens** - Solves the N-Queens problem using permutations and constraint checking.

## Unit 3

13. **P13 Blocks World** - Represents `on`, `clear`, and `on_table` facts and validates block-stacking states.
14. **P14 Course Advisory** - Recommends elective courses from a student's interests and skills.
15. **P15 Resolution and Unification** - Uses unification and resolution to prove a First Order Logic theorem.
16. **P16 Semantic Network and Forward Chaining** - Represents knowledge as a graph and derives new facts with rules.
17. **P17 Legal Eligibility Checker** - Determines voting, driving, and employment eligibility with rules.
18. **P18 Fault Diagnosis Expert System** - Diagnoses common car faults using IF-THEN production rules.

## Unit 4

19. **P19 Bayes' Theorem** - Calculates conditional and posterior probability for a diagnostic scenario.
20. **P20 Bayesian Network** - Computes joint and posterior probabilities for the Burglary-Alarm network.
21. **P21 Confidence Values** - Calculates confidence factors for rule-based conclusions.
22. **P22 Weather Prediction** - Predicts weather from humidity and temperature using probabilistic reasoning.
23. **P23 Tic-Tac-Toe Min-Max** - Selects the best Tic-Tac-Toe move using Min-Max search.
24. **P24 Alpha-Beta Pruning** - Compares Alpha-Beta Pruning with plain Min-Max on a game tree.

## Unit 5

25. **P25 Naive Bayes Classifier** - Classifies a small weather dataset using categorical Naive Bayes with Laplace smoothing.
26. **P26 Min-Max Scaling and Standardization** - Normalizes attendance and internal assessment data with two common scaling methods.
27. **P27 Exam Performance Prediction** - Predicts student performance from attendance and internal assessment scores using simple rules.
28. **P28 Bias-Variance Tradeoff** - Compares training and validation error for models with different complexity.
29. **P29 Confusion Matrix and Accuracy** - Calculates TP, TN, FP, FN, and accuracy from actual and predicted labels.
30. **P30 Loan Approval Classifier** - Predicts loan approval with a distance-based classifier and reports precision, recall, and F1-score.

## Running With SWI-Prolog

1. Install [SWI-Prolog](https://www.swi-prolog.org/Download.html).
2. Open a terminal in the folder containing a program.
3. Start SWI-Prolog and load a file:

```text
swipl
?- [P1_Knowledge_Base].
?- student_course(aman, Course).
```

Alternatively, run a file directly from a terminal:

```text
swipl -s Unit_1/P1_Knowledge_Base.pl
```

## Running the Python Programs

Unit 3 and Unit 4 programs require Python 3 and use only the standard library. Run a program from the repository root:

```text
python Unit_3/P13_Blocks_World.py
python Unit_4/P23_Tic_Tac_Toe_Min_Max.py
python Unit_5/P25_Naive_Bayes_Classifier.py
```
