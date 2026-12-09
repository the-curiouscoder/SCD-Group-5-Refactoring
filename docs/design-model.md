# Improved UML Class Diagram

## 1. Proposed Object-Oriented Design

The improved design separates dice management from scoring responsibilities.

### UML Class Diagram

```mermaid
classDiagram
    class DiceSet {
        -List~int~ dice
        +DiceSet(List~int~ dice)
        +get_counts() List~int~
    }

    class YatzyScorer {
        -DiceSet dice_set
        +YatzyScorer(DiceSet dice_set)
        +chance() int
        +yatzy() int
        +number_score(int face_value) int
        +score_pair() int
        +two_pair() int
        +three_of_a_kind() int
        +four_of_a_kind() int
        +small_straight() int
        +large_straight() int
        +full_house() int
    }

    YatzyScorer *-- DiceSet : contains
```

## 2. Class Responsibilities

### DiceSet
- Stores the five dice values.
- Provides access to dice frequency counts.
- Keeps dice-related data management separate from scoring calculations.

### YatzyScorer
- Calculates scores for different Yatzy categories.
- Uses DiceSet to access dice values and their frequencies.
- Keeps scoring operations organized in one class.

## 3. Design Improvement

The proposed design separates data management from scoring logic. This improves separation of responsibilities, reduces duplicated dice-counting logic, and makes the system easier to maintain and extend.