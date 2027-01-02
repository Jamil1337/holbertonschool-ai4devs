## Bug Report – bug1.py
- **Summary**: Syntax error in `if` statement and unreachable `zero` condition.
- **Root Cause**: Missing colon `:` after `if a > 5`, and `elif a < 6:` was placed before `elif a == 0:`, so `a = 0` matched `< 6` first and printed `"less"` instead of `"zero"`.
- **Resolution**: Added the colon `if a > 5:` (AI suggestion) and moved `elif a == 0:` above `elif a < 6:` (AI suggestion + manual verification).
- **Before / After**:
  ```python
  # Before
  if a > 5
      print('more')
  elif a < 0:
      print("negative")
  elif a < 6:
      print("less")
  elif a == 0:
      print('zero')

  # After
  if a > 5:
      print('more')
  elif a < 0:
      print("negative")
  elif a == 0:
      print('zero')
  elif a < 6:
      print("less")
**Lesson Learned: Always order mutually exclusive elif conditions from most specific to most general, and test boundary values like 0.**
## Bug Report – bug2.py
- **Summary**: Logical slicing error returning the string without its last character instead of the last character itself.
- **Root Cause**: Used `a[:-1]` (slice excluding the last element) instead of `a[-1]` (negative index of the last element).
- **Resolution**: Changed `z = a[:-1]` to `z = a[-1]` (AI suggestion).
- **Before / After**:
  ```python
  # Before
  z = a[:-1]

  # After
  z = a[-1]
**Lesson Learned: Remember that Python slice end indices are exclusive; use direct indexing (a[-1]) to get a single character.**
  ## Bug Report – bug3.py
- **Summary**: Runtime `ZeroDivisionError` when calculating the average of an empty list.
- **Root Cause**: Divided `total / count` without checking if `len(numbers)` is `0`.
- **Resolution**: Added an explicit guard `if count == 0: return 0` before the division (AI suggestion) and added `assert` checks in `__main__` (manual edit for verification).
- **Before / After**:
  ```python
  # Before
  count = len(numbers)
  for n in numbers:
      total += n
  return total / count

  # After
  count = len(numbers)
  if count == 0:
      return 0
  total = 0
  for n in numbers:
      total += n
  return total / count
**Lesson Learned: Always guard against empty inputs and division by zero when processing collections.**
  ## Bug Report – bug4.js
- **Summary**: Off-by-one loop error printing an extra `undefined` item.
- **Root Cause**: Used `i <= total` in the `for` loop instead of `i < total`, accessing `items[items.length]` which is out of bounds in 0-indexed JavaScript arrays.
- **Resolution**: Changed the loop condition from `i <= total` to `i < total` (AI suggestion).
- **Before / After**:
  ```javascript
  // Before
  for (let i = 0; i <= total; i++) {

  // After
  for (let i = 0; i < total; i++) {
**Lesson Learned: For 0-indexed arrays, loop bounds should use < length, not <= length.**
  ## Bug Report – bug5.sh
- **Summary**: Undefined variable typo causing an empty name to be printed for `"Bob"`.
- **Root Cause**: Inside the `if [ "$user" = "Bob" ]` branch, `$usr` was typed instead of `$user`.
- **Resolution**: Replaced `echo "Hello, $usr!"` with `echo "Hello, $user!"` (AI suggestion).
- **Before / After**:
  ```bash
  # Before
  echo "Hello, $usr!"

  # After
  echo "Hello, $user!"
**Lesson Learned: Double-check variable names in Bash scripts, since undefined variables silently expand to empty strings by default.**
