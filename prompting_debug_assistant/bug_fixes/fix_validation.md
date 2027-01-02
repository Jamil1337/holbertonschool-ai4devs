## Bug 1 – bug1_fixed.py
**Input**: `a = 10` (also tested with `a = 0`, `a = 3`, `a = -5`)  
**Expected Output**: `more` (for `10`), `zero` (for `0`), `less` (for `3`), `negative` (for `-5`)  
**Actual Output**: `more` ✅  

## Bug 2 – bug2_fixed.py
**Input**: `a = "Holberton123"`  
**Expected Output**: `Holberton123`, `3`, `lberton`, `e`, `rto`  
**Actual Output**: `Holberton123`, `3`, `lberton`, `e`, `rto` ✅  

## Bug 3 – bug3_fixed.py
**Input**: `[10, 20, 30]` and `[]`  
**Expected Output**: `Valid average: 20.0`, `Empty average: 0` (no `ZeroDivisionError`)  
**Actual Output**: `Valid average: 20.0`, `Empty average: 0` ✅  

## Bug 4 – bug4_fixed.js
**Input**: `["apple", "banana", "orange", "grape"]`  
**Expected Output**: `Total items: 4`, items `0` through `3` printed without `undefined`, `Finished printing.`  
**Actual Output**: `Total items: 4`, items `0` through `3` printed without `undefined`, `Finished printing.` ✅  

## Bug 5 – bug5_fixed.sh
**Input**: `("Alice" "Bob" "Charlie")`  
**Expected Output**: `Hello, Alice!`, `Hello, Bob!`, `Hello, Charlie!`, `Total users greeted: 3`  
**Actual Output**: `Hello, Alice!`, `Hello, Bob!`, `Hello, Charlie!`, `Total users greeted: 3` ✅
