# Manual Program Analysis

## Apache Commons IO - FilenameUtils.doNormalize() Method

### Selected Method Information

- **File**: `org/apache/commons/io/FilenameUtils.java`
- **Method**: `doNormalize(final String fileName, final char separator, final boolean keepSeparator)`
- **Lines**: 363-459 (97 lines)
- **Cyclomatic Complexity**: 30
- **Purpose**: Normalizes a file path by removing double and single period path steps

---

## Method Source Code with Statement Numbers

```java
// Statement 1
1.  private static String doNormalize(final String fileName, final char separator, final boolean keepSeparator) {
// Statement 2
2.      if (fileName == null) {
// Statement 3
3.          return null;
4.      }
// Statement 4
5.      requireNonNullChars(fileName);
// Statement 5
6.      int size = fileName.length();
// Statement 6
7.      if (size == 0) {
// Statement 7
8.          return fileName;
9.      }
// Statement 8
10.     final int prefix = getPrefixLength(fileName);
// Statement 9
11.     if (prefix < 0) {
// Statement 10
12.         return null;
13.     }
// Statement 11
14.     final char[] array = new char[size + 2];
// Statement 12
15.     fileName.getChars(0, fileName.length(), array, 0);
// Statement 13
16.     final char otherSeparator = flipSeparator(separator);
// Statement 14
17.     for (int i = 0; i < array.length; i++) {
// Statement 15
18.         if (array[i] == otherSeparator) {
// Statement 16
19.             array[i] = separator;
20.         }
21.     }
// Statement 17
22.     boolean lastIsDirectory = true;
// Statement 18
23.     if (array[size - 1] != separator) {
// Statement 19
24.         array[size++] = separator;
// Statement 20
25.         lastIsDirectory = false;
26.     }
// Statement 21
27.     for (int i = prefix != 0 ? prefix : 1; i < size; i++) {
// Statement 22
28.         if (array[i] == separator && array[i - 1] == separator) {
// Statement 23
29.             System.arraycopy(array, i, array, i - 1, size - i);
// Statement 24
30.             size--;
// Statement 25
31.             i--;
32.         }
33.     }
// Statement 26
34.     for (int i = prefix + 1; i < size; i++) {
// Statement 27
35.         if (array[i] == separator && array[i - 1] == '.' &&
36.                 (i == prefix + 1 || array[i - 2] == separator)) {
// Statement 28
37.             if (i == size - 1) {
// Statement 29
38.                 lastIsDirectory = true;
39.             }
// Statement 30
40.             System.arraycopy(array, i + 1, array, i - 1, size - i);
// Statement 31
41.             size -= 2;
// Statement 32
42.             i--;
43.         }
44.     }
// Statement 33
45.     outer:
46.     for (int i = prefix + 2; i < size; i++) {
// Statement 34
47.         if (array[i] == separator && array[i - 1] == '.' && array[i - 2] == '.' &&
48.                 (i == prefix + 2 || array[i - 3] == separator)) {
// Statement 35
49.             if (i == prefix + 2) {
// Statement 36
50.                 return null;
51.             }
// Statement 37
52.             if (i == size - 1) {
// Statement 38
53.                 lastIsDirectory = true;
54.             }
// Statement 39
55.             int j;
// Statement 40
56.             for (j = i - 4 ; j >= prefix; j--) {
// Statement 41
57.                 if (array[j] == separator) {
// Statement 42
58.                     System.arraycopy(array, i + 1, array, j + 1, size - i);
// Statement 43
59.                     size -= i - j;
// Statement 44
60.                     i = j + 1;
// Statement 45
61.                     continue outer;
62.                 }
63.             }
// Statement 46
64.             System.arraycopy(array, i + 1, array, prefix, size - i);
// Statement 47
65.             size -= i + 1 - prefix;
// Statement 48
66.             i = prefix + 1;
67.         }
68.     }
// Statement 49
69.     if (size <= 0) {
// Statement 50
70.         return EMPTY_STRING;
71.     }
// Statement 51
72.     if (size <= prefix) {
// Statement 52
73.         return new String(array, 0, size);
74.     }
// Statement 53
75.     if (lastIsDirectory && keepSeparator) {
// Statement 54
76.         return new String(array, 0, size);
77.     }
// Statement 55
78.     return new String(array, 0, size - 1);
79. }
```

---

## 1. Control Dependence Graph (CDG)

### Control Predicates Identified:

| Predicate ID | Statement # | Condition                                                                    |
| ------------ | ----------- | ---------------------------------------------------------------------------- |
| P1           | 2           | `fileName == null`                                                           |
| P2           | 7           | `size == 0`                                                                  |
| P3           | 11          | `prefix < 0`                                                                 |
| P4           | 17          | `i < array.length` (for loop)                                                |
| P5           | 18          | `array[i] == otherSeparator`                                                 |
| P6           | 23          | `array[size - 1] != separator`                                               |
| P7           | 27          | `i < size` (for loop)                                                        |
| P8           | 28          | `array[i] == separator && array[i - 1] == separator`                         |
| P9           | 34          | `i < size` (for loop)                                                        |
| P10          | 35          | `array[i] == separator && array[i - 1] == '.' && ...`                        |
| P11          | 37          | `i == size - 1`                                                              |
| P12          | 46          | `i < size` (for loop)                                                        |
| P13          | 47          | `array[i] == separator && array[i - 1] == '.' && array[i - 2] == '.' && ...` |
| P14          | 49          | `i == prefix + 2`                                                            |
| P15          | 52          | `i == size - 1`                                                              |
| P16          | 56          | `j >= prefix` (for loop)                                                     |
| P17          | 57          | `array[j] == separator`                                                      |
| P18          | 69          | `size <= 0`                                                                  |
| P19          | 72          | `size <= prefix`                                                             |
| P20          | 75          | `lastIsDirectory && keepSeparator`                                           |

### Control Dependence Relationships:

```
Entry Node
├── P1 (S2) → [S3]
├── S5, S6
├── P2 (S7) → [S8]
├── S10, S11
├── P3 (S11) → [S12]
├── S14, S15, S16
├── P4 (S17) → Loop Body
│   └── P5 (S18) → [S19]
├── S22
├── P6 (S23) → [S24, S25]
├── P7 (S27) → Loop Body
│   └── P8 (S28) → [S29, S30, S31]
├── P9 (S34) → Loop Body
│   └── P10 (S35)
│       ├── P11 (S37) → [S38]
│       └── S40, S41, S42
├── P12 (S46) → Loop Body
│   └── P13 (S47)
│       ├── P14 (S49) → [S50]
│       ├── P15 (S52) → [S53]
│       ├── S55
│       └── P16 (S56) → Loop Body
│           └── P17 (S57) → [S58, S59, S60, S61]
│       └── S64, S65, S66
├── P18 (S69) → [S70]
├── P19 (S72) → [S73]
├── P20 (S75) → [S76]
└── S78
```

### Forward Dominance Table:

| Node  | Dominates        | Immediately Dominates |
| ----- | ---------------- | --------------------- |
| Entry | All nodes        | S2                    |
| S2    | S2, S3, S5, ...  | S5                    |
| S5    | S5, S7, ...      | S7                    |
| S7    | S7, S8, S10, ... | S10                   |
| S10   | S10, S11, ...    | S11                   |
| S11   | S11, S14, ...    | S14                   |
| S17   | S17, S22, ...    | S22                   |
| S27   | S27, S34, ...    | S34                   |
| S34   | S34, S46, ...    | S46                   |
| S46   | S46, S69, ...    | S69                   |

### Post-Dominance Table:

| Node | Post-Dominates          | Immediately Post-Dominates |
| ---- | ----------------------- | -------------------------- |
| Exit | All nodes               | S78                        |
| S78  | S78, S76, S73, S70, ... | S75, S72, S69              |
| S3   | S3                      | - (returns)                |
| S8   | S8                      | - (returns)                |
| S12  | S12                     | - (returns)                |
| S50  | S50                     | - (returns)                |
| S70  | S70                     | - (returns)                |
| S73  | S73                     | - (returns)                |
| S76  | S76                     | - (returns)                |

---

## 2. Data Dependence Graph (DDG)

### Variables Identified:

1. **fileName** (parameter)
2. **separator** (parameter)
3. **keepSeparator** (parameter)
4. **size** (local)
5. **prefix** (local)
6. **array** (local)
7. **otherSeparator** (local)
8. **i** (loop variables - multiple)
9. **lastIsDirectory** (local)
10. **j** (loop variable)

### Def-Use Chains:

#### Variable: `fileName`

- **Def**: S1 (parameter)
- **Use**: S2 (null check), S5 (method call), S6 (length), S15 (getChars)

#### Variable: `size`

- **Def**: S6 (initial), S24 (decrement), S30 (decrement), S31 (decrement), S43 (subtract), S47 (subtract)
- **Use**: S7 (comparison), S14 (array size), S23 (index), S27 (loop condition), S28 (comparison), S34 (loop condition), S37 (comparison), S46 (loop condition), S52 (comparison), S69 (comparison), S72 (comparison), S78 (string creation)

#### Variable: `prefix`

- **Def**: S10 (getPrefixLength call)
- **Use**: S11 (comparison), S27 (ternary), S34 (addition), S35 (comparison), S46 (addition), S49 (comparison), S56 (comparison), S64 (arraycopy), S65 (subtraction), S66 (addition)

#### Variable: `array`

- **Def**: S14 (new array), S19 (element assignment), S24 (element assignment), S29 (System.arraycopy), S40 (System.arraycopy), S58 (System.arraycopy), S64 (System.arraycopy)
- **Use**: S15 (getChars target), S17 (length), S18 (element access), S19 (element access), S23 (element access), S28 (element access), S29 (arraycopy source/dest), S35 (element access), S37 (element access), S40 (arraycopy source/dest), S47 (element access), S57 (element access), S58 (arraycopy source/dest), S64 (arraycopy source/dest), S73 (String constructor), S76 (String constructor), S78 (String constructor)

#### Variable: `lastIsDirectory`

- **Def**: S22 (true), S25 (false), S38 (true), S53 (true)
- **Use**: S75 (boolean AND)

#### Variable: `otherSeparator`

- **Def**: S16 (flipSeparator call)
- **Use**: S18 (comparison)

#### Variable: `i` (multiple instances)

- **Def**: S17 (loop init), S17 (increment), S27 (loop init), S27 (increment), S31 (decrement), S34 (loop init), S34 (increment), S42 (decrement), S46 (loop init), S46 (increment), S60 (assignment), S66 (assignment)
- **Use**: S17 (condition), S18 (array index), S19 (array index), S27 (condition), S28 (array index), S29 (operations), S30 (operation), S31 (operation), S34 (condition), S35 (array index), S37 (comparison), S40 (operations), S41 (operation), S42 (operation), S46 (condition), S47 (array index), S49 (comparison), S52 (comparison), S56 (init expression), S58 (operations), S59 (operation), S60 (operation), S64 (operations), S65 (operation)

#### Variable: `j`

- **Def**: S55 (declaration), S56 (loop init), S56 (decrement)
- **Use**: S56 (condition), S57 (array index), S58 (operations), S59 (operation), S60 (operation)

### Data Dependency Edges (Simplified):

```
fileName (S1) → S2, S5, S6, S15
size (S6) → S7, S14, S23, S27, S28, S34, S37, S46, S52, S69, S72, S78
size (S24) → subsequent uses of size
size (S30) → subsequent uses of size
size (S31) → subsequent uses of size
size (S43) → subsequent uses of size
size (S47) → subsequent uses of size
prefix (S10) → S11, S27, S34, S35, S46, S49, S56, S64, S65, S66
array (S14) → all array accesses and modifications
array (S19) → subsequent array accesses
array (S24) → subsequent array accesses
array (S29) → subsequent array accesses
array (S40) → subsequent array accesses
array (S58) → subsequent array accesses
array (S64) → subsequent array accesses
lastIsDirectory (S22) → S75
lastIsDirectory (S25) → S75
lastIsDirectory (S38) → S75
lastIsDirectory (S53) → S75
otherSeparator (S16) → S18
i (multiple defs) → multiple uses within loops
j (S55, S56) → S56, S57, S58, S59, S60
```

### Unused Variables:

- None identified (all variables are used)

### Redefined Variables:

- **size**: Redefined multiple times (S24, S30, S31, S43, S47)
- **array**: Modified multiple times through element assignment and System.arraycopy
- **lastIsDirectory**: Redefined multiple times (S22, S25, S38, S53)
- **i**: Multiple loop variables with same name in different scopes

---

## 3. Program Dependence Graph (PDG)

The Program Dependence Graph combines both control and data dependencies:

### Legend:

- **Solid arrows** (→): Data dependencies
- **Dashed arrows** (⇢): Control dependencies

### PDG Visualization:

```
Entry (Method Start)
  ⇢ S1: Method signature
  ⇢ S2: if (fileName == null)
      ⇢ S3: return null

  ⇢ S5: requireNonNullChars(fileName)
      ← fileName (S1)

  ⇢ S6: size = fileName.length()
      ← fileName (S1)

  ⇢ S7: if (size == 0)
      ← size (S6)
      ⇢ S8: return fileName
          ← fileName (S1)

  ⇢ S10: prefix = getPrefixLength(fileName)
      ← fileName (S1)

  ⇢ S11: if (prefix < 0)
      ← prefix (S10)
      ⇢ S12: return null

  ⇢ S14: array = new char[size + 2]
      ← size (S6)

  ⇢ S15: fileName.getChars(...)
      ← fileName (S1), array (S14), size (S6)

  ⇢ S16: otherSeparator = flipSeparator(separator)
      ← separator (S1)

  ⇢ S17: for (i = 0; i < array.length; i++)
      ← array (S14)
      ⇢ S18: if (array[i] == otherSeparator)
          ← array (S14), otherSeparator (S16), i (S17)
          ⇢ S19: array[i] = separator
              ← array (S14), i (S17), separator (S1)
              → array (modified)

  ⇢ S22: lastIsDirectory = true

  ⇢ S23: if (array[size - 1] != separator)
      ← array (S19), size (S6), separator (S1)
      ⇢ S24: array[size++] = separator
          ← array (S19), size (S6), separator (S1)
          → size (modified), array (modified)
      ⇢ S25: lastIsDirectory = false
          → lastIsDirectory (modified)

  ⇢ S27: for (i = (prefix != 0 ? prefix : 1); i < size; i++)
      ← prefix (S10), size (S24 or S6)
      ⇢ S28: if (array[i] == separator && array[i - 1] == separator)
          ← array (S24), i (S27), separator (S1)
          ⇢ S29: System.arraycopy(...)
              ← array (S24), i (S27), size (S24 or S6)
              → array (modified)
          ⇢ S30: size--
              ← size (S24 or S6)
              → size (modified)
          ⇢ S31: i--
              ← i (S27)
              → i (modified)

  ⇢ S34: for (i = prefix + 1; i < size; i++)
      ← prefix (S10), size (S30 or previous)
      ⇢ S35: if (array[i] == separator && array[i - 1] == '.' && ...)
          ← array (S29), i (S34), separator (S1), prefix (S10)
          ⇢ S37: if (i == size - 1)
              ← i (S34), size (S30 or previous)
              ⇢ S38: lastIsDirectory = true
                  → lastIsDirectory (modified)
          ⇢ S40: System.arraycopy(...)
              ← array (S29), i (S34), size (S30 or previous)
              → array (modified)
          ⇢ S41: size -= 2
              ← size (S30 or previous)
              → size (modified)
          ⇢ S42: i--
              ← i (S34)
              → i (modified)

  ⇢ S46: outer: for (i = prefix + 2; i < size; i++)
      ← prefix (S10), size (S41 or previous)
      ⇢ S47: if (array[i] == separator && array[i - 1] == '.' && array[i - 2] == '.' && ...)
          ← array (S40), i (S46), separator (S1), prefix (S10)
          ⇢ S49: if (i == prefix + 2)
              ← i (S46), prefix (S10)
              ⇢ S50: return null
          ⇢ S52: if (i == size - 1)
              ← i (S46), size (S41 or previous)
              ⇢ S53: lastIsDirectory = true
                  → lastIsDirectory (modified)
          ⇢ S55: int j
          ⇢ S56: for (j = i - 4; j >= prefix; j--)
              ← i (S46), prefix (S10)
              ⇢ S57: if (array[j] == separator)
                  ← array (S40), j (S56), separator (S1)
                  ⇢ S58: System.arraycopy(...)
                      ← array (S40), i (S46), j (S56), size (S41 or previous)
                      → array (modified)
                  ⇢ S59: size -= i - j
                      ← size (S41 or previous), i (S46), j (S56)
                      → size (modified)
                  ⇢ S60: i = j + 1
                      ← j (S56)
                      → i (modified)
                  ⇢ S61: continue outer
          ⇢ S64: System.arraycopy(...)
              ← array (S40 or S58), i (S46 or S60), prefix (S10), size (S41 or S59)
              → array (modified)
          ⇢ S65: size -= i + 1 - prefix
              ← size (S41 or S59), i (S46 or S60), prefix (S10)
              → size (modified)
          ⇢ S66: i = prefix + 1
              ← prefix (S10)
              → i (modified)

  ⇢ S69: if (size <= 0)
      ← size (S65 or previous)
      ⇢ S70: return EMPTY_STRING

  ⇢ S72: if (size <= prefix)
      ← size (S65 or previous), prefix (S10)
      ⇢ S73: return new String(array, 0, size)
          ← array (S64 or previous), size (S65 or previous)

  ⇢ S75: if (lastIsDirectory && keepSeparator)
      ← lastIsDirectory (S25, S38, or S53), keepSeparator (S1)
      ⇢ S76: return new String(array, 0, size)
          ← array (S64 or previous), size (S65 or previous)

  ⇢ S78: return new String(array, 0, size - 1)
      ← array (S64 or previous), size (S65 or previous)

Exit
```

### High-Complexity Areas (Nodes with Many Dependencies):

1. **array variable** - Modified and accessed throughout the method

   - Control dependencies: Multiple nested loops and conditionals
   - Data dependencies: System.arraycopy operations, element assignments
   - High complexity due to in-place modifications

2. **size variable** - Modified in multiple locations

   - Control dependencies: Multiple conditional checks
   - Data dependencies: Decremented and subtracted in various places
   - Contributes to complexity through multiple redefinitions

3. **Nested loop at S46 (double period handling)** - Most complex section

   - Contains nested loop (S56)
   - Multiple conditional checks (S47, S49, S52, S57)
   - Complex control flow with labeled continue statement
   - Multiple array modifications

4. **Variable i** - Multiple loop variables with same name
   - Used in 4 different for loops
   - Modified conditionally within loops (S31, S42)
   - Reassigned in complex logic (S60, S66)

---

## 4. Analysis and Observations

### Complexity Factors:

1. **Multiple Loops**: 4 for loops (S17, S27, S34, S46)
2. **Nested Conditionals**: Deep nesting especially in double period handling
3. **Multiple Exit Points**: 7 return statements
4. **In-place Array Modifications**: Complex state changes
5. **Labeled Continue**: Non-linear control flow (S61)
6. **Variable Reuse**: Loop variable 'i' used in multiple scopes

### Potential Issues:

1. **High Cyclomatic Complexity (30)**

   - Difficult to test all paths
   - Hard to understand and maintain
   - Error-prone due to complexity

2. **Side Effects**

   - Multiple modifications to `array` and `size`
   - Makes reasoning about state difficult

3. **Long Method (97 lines)**
   - Violates Single Responsibility Principle
   - Handles multiple concerns (separator fixing, slash removal, period handling)

### Refactoring Suggestions:

1. **Extract Methods**:

   ```
   - extractFixSeparators(array, separator)
   - extractRemoveAdjoiningSlashes(array, size, prefix)
   - extractRemoveSinglePeriods(array, size, prefix)
   - extractRemoveDoublePeriods(array, size, prefix)
   - extractBuildResult(array, size, prefix, lastIsDirectory, keepSeparator)
   ```

2. **Simplify Control Flow**:

   - Replace labeled continue with method extraction
   - Reduce nesting levels
   - Use early returns more consistently

3. **Improve Variable Management**:

   - Use descriptive names for loop variables
   - Avoid reusing variable names
   - Consider using immutable structures where possible

4. **Reduce State Mutations**:

   - Consider using a mutable wrapper class for array and size
   - Use functional approaches where feasible

5. **Add Intermediate Comments**:
   - Each major section already has comments, but more inline documentation would help

---

## 5. Summary

This method demonstrates high complexity due to:

- Multiple nested loops and conditionals
- Complex string/array manipulation logic
- Multiple exit points
- In-place modifications of state

The CDG, DDG, and PDG reveal intricate dependencies that make the method difficult to:

- Test comprehensively
- Debug when issues arise
- Modify safely without introducing bugs

**Recommendation**: Refactor into smaller, focused methods with clear responsibilities and reduced complexity.

---

### Metrics Summary:

| Metric                      | Value          |
| --------------------------- | -------------- |
| Lines of Code               | 97             |
| Cyclomatic Complexity       | 30             |
| Number of Variables         | 10             |
| Number of Loops             | 4 (+ 1 nested) |
| Number of Conditionals      | 20             |
| Number of Return Statements | 7              |
| Maximum Nesting Depth       | 5              |
| Number of Method Calls      | 4              |
