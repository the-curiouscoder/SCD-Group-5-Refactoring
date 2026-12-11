# Baseline Code Analysis: Yatzy Refactoring Kata

## 1. Project Overview

The Yatzy project is a Python-based dice scoring system. It provides scoring methods for different Yatzy categories, including chance, number combinations, pairs, straights, and full house.

The purpose of this analysis is to identify existing code smells and document suitable Fowler refactoring techniques before modifying the source code.

## 2. Identified Code Smells

### 2.1 Duplicated Code

**Location:** `score_pair()`, `two_pair()`, `three_of_a_kind()`, `four_of_a_kind()`, `smallStraight()`, `largeStraight()`, and `fullHouse()`.

**Problem:** Multiple methods repeat the same logic for creating a frequency-counting list and counting dice values.

**Proposed Refactoring:** Extract Method.

### 2.2 Poorly Named Variables and Parameters

**Location:** Variables such as `at`, `s`, `t`, `_2`, `_3`, and parameters such as `_5`.

**Problem:** These names do not clearly communicate their purpose, making the code harder to understand and maintain.

**Proposed Refactoring:** Rename Variable and Rename Parameter.

### 2.3 Duplicated Scoring Logic

**Location:** `ones()`, `twos()`, and `threes()`.

**Problem:** These methods follow almost identical structures. Each checks five dice and adds the corresponding face value when a match is found.

**Proposed Refactoring:** Extract Method.

### 2.4 Repetitive Object Initialization

**Location:** `__init__()`.

**Problem:** The constructor creates a five-element list and then assigns each parameter to a separate index. This creates unnecessary repetitive statements.

**Proposed Refactoring:** Simplify the initialization by directly constructing the dice list.

### 2.5 Complex Conditional Logic

**Location:** `fullHouse()`.

**Problem:** The method uses multiple flags and loops to identify a pair and a triple before calculating the final score. Its logic can be made easier to understand by separating the individual responsibilities.

**Proposed Refactoring:** Decompose Conditional and Extract Method.

## 3. Baseline Testing

The original implementation was tested using pytest before refactoring.

**Command:**

```bash
python -m pytest -v
```

**Baseline Result:** 15 tests passed.

These tests will be used as characterization tests to verify that refactoring does not change the program's existing external behavior.