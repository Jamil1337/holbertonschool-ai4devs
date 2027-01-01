## Bug 1 – bug1.py
**Intended Behavior**: Classify the number `a` and print `"more"` if `a > 5`, `"negative"` if `a < 0`, `"zero"` if `a == 0`, or `"less"` otherwise.  
**Issue Type**: Syntax error (and logical error).  
**Notes**: Missing colon `:` at the end of `if a > 5` causes a `SyntaxError`. Additionally, `elif a < 6:` comes before `elif a == 0:`, making the zero branch unreachable when `a` is `0`.

## Bug 2 – bug2.py
**Intended Behavior**: Print the full string and extract specific substrings/characters using Python string slicing (e.g., the last character, a middle slice, and individual indices).  
**Issue Type**: Logical error / Off-by-one slicing error.  
**Notes**: `a[:-1]` returns everything *except* the last character (`"Holberton12"`) instead of the last character (`a[-1]`). In addition, slices like `a[2:-3]` and `a[5:8]` exclude the ending index, which can lead to unexpected substrings if inclusive bounds were assumed.

## Bug 3 – bug3.py
**Intended Behavior**: Calculate and print the average of a list of numbers.  
**Issue Type**: Runtime exception.  
**Notes**: Raises `ZeroDivisionError` when the list is empty because `len(numbers)` is `0`.

## Bug 4 – bug4.js
**Intended Behavior**: Print each element of the array along with its index.  
**Issue Type**: Off-by-one error.  
**Notes**: The `for` loop uses `i <= total` instead of `i < total`, causing an extra iteration that prints `undefined` at the end.

## Bug 5 – bug5.sh
**Intended Behavior**: Greet every user in the array and print the total count.  
**Issue Type**: Runtime / logical error (undefined variable).  
**Notes**: Inside the `if` branch for `"Bob"`, `$usr` is used instead of `$user`, so it prints an empty name (`Hello, !`).
