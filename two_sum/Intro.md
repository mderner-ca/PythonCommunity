# The _Two Sum_ Problem

So, this problem is available on [LeetCode](https://leetcode.com/problems/two-sum/description/).

> Given an array of integers `nums` and an integer `target`, return indices of the two numbers such that they add up to `target`.
> You may assume that each input would have exactly one solution, and you may not use the same element twice.


# Some pointers


## Iterating a list

You can loop through the content of a list called `nums` with:

```python
for number in nums:
    # Do something
    print(f"This element of the list is {number}")
```
[for loop docs](https://docs.python.org/3/reference/compound_stmts.html#the-for-statement)


## Iterating a list _and_ tracking the index

You can iterate through the items in a list whilst also tracking the index with the `enumerate` function:
```python
for index, number in enumerate(nums):
    # Do something
    print(f"The element at index {index} is {number}")
```
[enumerate doc](https://docs.python.org/3/library/functions.html#enumerate)


## Checking whether something is in a list

If you want to check whether a number is in a list, you can use the `in` keyword. You can check the opposite by prepending `in` with the keyword `not`:
```python
a_list = [1, 2, 3, 4, 5]
if 1 in a_list:
    print("1 is in here!")
else:
    print("1 is not in here! :(")

if 'elephant' not in a_list:
    print("There's no elephant!")
else:
    print("There IS an elephant")
```
[Official lists tutorial](https://docs.python.org/3/library/functions.html#enumerate)


## Checking the index of a value

If you want to know where something is in a list you use the `.index` function on a list:
```python
a_list = [1, 2, 3, 'elephant', 4, 5]
if 'elephant' in a_list:
    index = a_list.index('elephant')
    print(f"The elephant is in index {index}")
```

The docs for a list aren't straightforward. Lists have [their own method at the top of it's doc](https://docs.python.org/3.14/library/stdtypes.html#list), it's also a sequence and so shares the [common sequence methods](https://docs.python.org/3.14/library/stdtypes.html#common-sequence-operations), and it's a mutable sequence so it shares [the mutable sequence methods](https://docs.python.org/3.14/library/stdtypes.html#mutable-sequence-types). Just be careful with things like `.sort` and `.reverse`, those are _'in place'_ methods that don't return anything.

## Checking equality and inequality

If you want to check that stuff we have the usual suite of logical operators:
```python
if 1 != 2:  # not equal
    print("obvo!")

if 1 == 2:  # equal
    print("major surprise!")

# < is less than
# <= is less than or equal
# > is greater than
# >= is greater than or equal

# Python will let you handle a more mathematically framed logical
# expression like this:
x = 3
if 1 <= x < 4:
    print("x is in range [1, 4)")
```
You _could_ [read about it](https://docs.python.org/3/library/stdtypes.html#comparisons) if you wanted but there's not a lot in there because there's not a lot to say

