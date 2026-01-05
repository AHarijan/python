#==================================================================================
# TUPLE (tuple) DATA TYPE IN PYTHON
#==================================================================================
"""
NOTES:
- Tuple is an ordered collection of elements
- Tuple is IMMUTABLE (cannot be changed after creation)
- Tuple allows duplicate values
- Tuple can store multiple data types

- Tuples are faster than lists
- Tuples use less memory than lists
- Tuples can be used as dictionary keys (lists cannot)
"""

# Creating tuples
numbers_tuple = (1, 2, 3, 4, 5)
names_tuple = ("Alice", "Bob", "Charlie")
mixed_tuple = (1, "Python", 3.14, True, [1, 2], {"name": "John"})

print("Numbers tuple:", numbers_tuple)
print("Names tuple:", names_tuple)
print("Mixed tuple:", mixed_tuple)

# Check data type
print("Type of numbers_tuple:", type(numbers_tuple))

# Tuple with duplicates (allowed)
duplicate_tuple = (1, 2, 2, 3, 3, 3, 4)
print("Tuple with duplicates:", duplicate_tuple)

#==================================================================================
# SINGLE ELEMENT TUPLE (IMPORTANT!)
#==================================================================================
"""
NOTES:
- Single element tuple MUST have trailing comma
- Without comma, it's just a value in parentheses, not a tuple
- This is a common mistake for beginners
"""

# Correct single element tuple
single_tuple = (5,)
print("\nSingle element tuple:", single_tuple)
print("Type:", type(single_tuple))

# Wrong - this is NOT a tuple
not_a_tuple = (5)
print("Not a tuple (just integer):", not_a_tuple)
print("Type:", type(not_a_tuple))

# Single element with trailing comma
single_string_tuple = ("hello",)
print("Single string tuple:", single_string_tuple)
print("Type:", type(single_string_tuple))

#==================================================================================
# TUPLE WITHOUT PARENTHESES (TUPLE PACKING)
#==================================================================================
"""
NOTES:
- Tuples can be created without parentheses
- Comma makes it a tuple, not parentheses
- Parentheses are optional but recommended for clarity
"""

# Tuple without parentheses
packed_tuple = 1, 2, 3, 4
print("\nTuple created without parentheses:", packed_tuple)
print("Type:", type(packed_tuple))

# Single element without parentheses
single_packed = 5,
print("Single element tuple without parentheses:", single_packed)
print("Type:", type(single_packed))

#==================================================================================
# EMPTY TUPLE
#==================================================================================
"""
NOTES:
- Empty tuple is created with empty parentheses ()
- Less common than empty lists since tuples are immutable
"""

empty_tuple = ()
print("\nEmpty tuple:", empty_tuple)
print("Type:", type(empty_tuple))
print("Length of empty tuple:", len(empty_tuple))

#==================================================================================
# TUPLE INDEXING
#==================================================================================
"""
NOTES:
- Tuple is a sequence type like lists
- Indexing starts from 0
- Positive index: access from start
- Negative index: access from end
"""

sample_tuple = ("a", "b", "c", "d", "e")
print("\nSample tuple:", sample_tuple)
print("First element [0]:", sample_tuple[0])
print("Second element [1]:", sample_tuple[1])
print("Last element [4]:", sample_tuple[4])

# Negative indexing
print("Last element [-1]:", sample_tuple[-1])
print("Second last element [-2]:", sample_tuple[-2])
print("First element using negative index [-5]:", sample_tuple[-5])

# Index out of range error
# print(sample_tuple[10])  # IndexError: tuple index out of range

#==================================================================================
# LENGTH OF TUPLE
#==================================================================================
"""
NOTES:
- len() returns number of elements in the tuple
- Counts all elements including duplicates
"""

my_tuple = (10, 20, 30, 40, 50)
print("\nTuple:", my_tuple)
print("Length of tuple:", len(my_tuple))

duplicate_tuple = (1, 1, 2, 2, 3, 3)
print("Tuple with duplicates:", duplicate_tuple)
print("Length (counts duplicates):", len(duplicate_tuple))

#==================================================================================
# TUPLE SLICING
#==================================================================================
"""
NOTES:
- Slicing extracts part of the tuple
- Returns a new tuple
- Last index is NOT included
- Syntax: tuple[start:end:step]
- Original tuple remains unchanged
"""

print("\nSample tuple for slicing:", sample_tuple)
print("Elements [0:3]:", sample_tuple[0:3])
print("Elements [:3]:", sample_tuple[:3])
print("Elements [2:]:", sample_tuple[2:])
print("All elements [:]:", sample_tuple[:])
print("Elements [-3:-1]:", sample_tuple[-3:-1])
print("Every second element [::2]:", sample_tuple[::2])
print("Elements with step 2 [1:5:2]:", sample_tuple[1:5:2])

# Reverse tuple using slicing
print("Reversed tuple [::-1]:", sample_tuple[::-1])
print("Reverse with step 2 [::-2]:", sample_tuple[::-2])

#==================================================================================
# TUPLE IS IMMUTABLE (VERY IMPORTANT!)
#==================================================================================
"""
NOTES:
- Cannot modify, add, or remove elements after creation
- Cannot change element values
- This is the KEY difference between tuples and lists
- Immutability makes tuples faster and more memory efficient
- Immutability allows tuples to be used as dictionary keys
"""

immutable_tuple = (10, 20, 30)
print("\nOriginal tuple:", immutable_tuple)

# Cannot modify elements
# immutable_tuple[0] = 100  # TypeError: 'tuple' object does not support item assignment
print("Cannot modify tuple elements - tuples are immutable")

#==================================================================================
# TUPLE WITH MUTABLE ELEMENTS (IMPORTANT CONCEPT!)
#==================================================================================
"""
NOTES:
- Tuple itself is immutable
- But if tuple contains mutable objects (like lists), those can be modified
- This is an important distinction in Python
"""

tuple_with_list = (1, 2, [3, 4, 5])
print("\nTuple with list inside:", tuple_with_list)

# Cannot change tuple itself
# tuple_with_list[0] = 100  # TypeError

# But can modify the mutable object inside
tuple_with_list[2].append(6)
print("After modifying list inside tuple:", tuple_with_list)

tuple_with_list[2][0] = 999
print("After changing list element:", tuple_with_list)

print("Tuple structure unchanged, but list content modified")

#==================================================================================
# TUPLE CONCATENATION
#==================================================================================
"""
NOTES:
- Can combine tuples using + operator
- Creates a NEW tuple
- Original tuples remain unchanged
- Cannot use += on tuple variable (creates new tuple)
"""

tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
print("\ntuple1:", tuple1)
print("tuple2:", tuple2)
print("Concatenated tuple1 + tuple2:", tuple1 + tuple2)
print("Original tuple1:", tuple1)
print("Original tuple2:", tuple2)

# In list, if we create same variable for concatenation it will be changed duw to mutability
# l1 = [1,2,3]
# l2 = [4,5,6]
# l1 = l1 + l2
# print("Concatenated l1 + l2:", l1)
# print("Original l1:", l1)
# print("Original l2:", l2)


# Multiple concatenation
tuple3 = (7, 8)
combined = tuple1 + tuple2 + tuple3
print("Combining three tuples:", combined)

# Using += (creates new tuple)
tuple_x = (1, 2)
print("\nOriginal tuple_x:", tuple_x)
print("ID of tuple_x:", id(tuple_x))
tuple_x += (3, 4)
print("After tuple_x += (3, 4):", tuple_x)
print("ID of new tuple_x (different):", id(tuple_x))
print("Note: += creates a new tuple, doesn't modify original")

#==================================================================================
# TUPLE REPETITION
#==================================================================================
"""
NOTES:
- Can repeat tuples using * operator
- Creates a new tuple with repeated elements
- Useful for initialization
"""

repeat_tuple = (1, 2, 3)
print("\nOriginal tuple:", repeat_tuple)
print("Repeated 3 times:", repeat_tuple * 3)
print("Repeated 2 times:", repeat_tuple * 2)

# Creating tuple with same value
zeros = (0,) * 5
print("Tuple of 5 zeros:", zeros)

# Empty tuple repetition
empty = () * 10
print("Empty tuple repeated:", empty)

#==================================================================================
# CHECKING ELEMENT IN TUPLE (MEMBERSHIP OPERATORS)
#==================================================================================
"""
NOTES:
- 'in' operator checks if element exists
- 'not in' operator checks if element doesn't exist
- Returns True or False
- Searches through entire tuple (slower for large tuples)
"""

fruits_tuple = ("apple", "banana", "cherry", "date")
print("\nFruits tuple:", fruits_tuple)
print("Is 'banana' in tuple?", "banana" in fruits_tuple)
print("Is 'grape' in tuple?", "grape" in fruits_tuple)
print("Is 'grape' not in tuple?", "grape" not in fruits_tuple)

numbers = (10, 20, 30, 40, 50)
print("\nNumbers tuple:", numbers)
print("Is 30 in tuple?", 30 in numbers)
print("Is 100 in tuple?", 100 in numbers)