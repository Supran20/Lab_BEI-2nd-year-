# LAB 1: Python Basics

## Objectives

1. To understand the built-in data structures of Python: list, tuple, set and dictionary.
2. To learn the syntax used to create and access each data structure.
3. To observe the behaviour of each data structure by running simple Python programs.

## Theory

A data structure is a way of organising and storing data in memory so that it can be accessed and modified efficiently. Python provides four commonly used built-in data structures.

These structures provide different ways to organise information according to how it will be used. The choice of a suitable structure affects how data is stored, searched, updated and processed. Python allows a collection to contain values such as integers, floating-point numbers, strings and even other collections. The built-in structures also provide methods that make common operations easier and reduce the amount of code required.

An important difference between these structures is mutability. A mutable object can be changed after it is created, whereas an immutable object cannot be modified in place. Indexing is used to access an item by its position, while slicing is used to obtain a part of an ordered sequence. Lists and tuples support both indexing and slicing. Sets do not use positions, and dictionaries use keys to locate values.

### 1. List

A list is an ordered, mutable (changeable) collection of items. It allows duplicate values and can hold items of different data types. Items are accessed using a zero-based index.

Lists are useful when a program needs to maintain a sequence whose contents may change during execution. Common list methods include:

- `append()` adds an item.
- `extend()` adds several items.
- `insert()` places an item at a chosen position.
- `remove()` deletes a matching value.
- `pop()` removes and returns an item.
- `sort()` arranges items.

The `len()` function returns the number of elements. A list can also contain another list, known as a nested list, which is useful for representing rows and columns of data.

**Syntax:**

```python
list_name = [item1, item2, item3]
list_name[index]
list_name.append(item)
list_name[index] = value
```

### 2. Tuple

A tuple is an ordered, immutable collection of items. Once created, its elements cannot be added, removed or changed. Tuples allow duplicate values.

Tuples are suitable for storing a group of values that should remain fixed throughout a program. Their immutable nature helps protect the stored values from accidental changes. A tuple can be used to represent related data, such as coordinates or records containing a fixed set of fields. The `count()` method counts how many times a value occurs, and `index()` returns the position of a specified value. Tuple packing combines values into a tuple, while unpacking assigns tuple elements to separate variables.

**Syntax:**

```python
tuple_name = (item1, item2, item3)
tuple_name[index]
single_item = (item1,)
```

### 3. Set

A set is an unordered collection of unique items. Duplicate values are automatically removed, and items cannot be accessed by index.

Sets are useful when uniqueness is important, such as when removing repeated entries from a collection. They support mathematical operations including union, intersection and difference. Union combines the elements of two sets, intersection returns only the elements common to both, and difference returns elements present in one set but absent from the other. The `in` operator can be used to test membership. Since sets are unordered, their displayed order is not guaranteed.

**Syntax:**

```python
set_name = {item1, item2, item3}
empty_set = set()
set_name.add(item)
set_name.remove(item)
```

### 4. Dictionary

A dictionary is a mutable collection of key-value pairs. Each key must be unique and immutable, and it is used to access its corresponding value. From Python 3.7 onwards, dictionaries preserve insertion order.

Dictionaries are useful for representing information in which each value has a meaningful label. For example, a student's record can store a name, roll number and marks under separate keys. Values can be accessed with square brackets or with the `get()` method. The `keys()`, `values()` and `items()` methods provide access to keys, values and key-value pairs. The `update()` method adds or changes entries, while `pop()` removes an entry using its key. A dictionary can also be traversed using a `for` loop.

**Syntax:**

```python
dict_name = {key1: value1, key2: value2}
dict_name[key]
dict_name[new_key] = value
```

### Choosing a Data Structure

In practice, lists are selected when order and frequent modification are required, tuples for fixed groups of values, sets when duplicates must be eliminated or membership tests are needed, and dictionaries when values need to be retrieved through unique keys. Understanding these properties helps a programmer choose a structure that makes the program clearer and easier to maintain.

**Table 1: Comparison of Python data structures**

| Structure | Ordered | Mutable | Duplicates | Brackets |
|-----------|---------|---------|------------|----------|
| List | Yes | Yes | Allowed | `[ ]` |
| Tuple | Yes | No | Allowed | `( )` |
| Set | No | Yes | Not allowed | `{ }` |
| Dictionary | Yes (3.7+) | Yes | Unique keys | `{ key: value }` |

## Discussion

In this lab, the built-in data structures of Python, namely list, tuple, set and dictionary, were studied and implemented using simple Python programs. Their syntax, methods of creation, and ways of accessing and modifying elements were observed.

Lists were found to be ordered and mutable, allowing elements to be added, removed and modified. Tuples were observed to be ordered but immutable, meaning their elements cannot be changed after creation. Sets were used to store unique elements and automatically removed duplicate values. Dictionaries were used to store data in key-value pairs, making it easier to access values using their respective keys.

By executing different Python programs, the behaviour and characteristics of each data structure were understood. The experiment helped identify the differences between these structures and their appropriate uses in Python programming.

## Conclusion

The experiment was successfully completed, and the four built-in data structures of Python were studied. Their syntax, creation, accessing methods and basic operations were understood through practical implementation. The experiment provided a clear understanding of how lists, tuples, sets and dictionaries work and how they can be used to store and manage data efficiently in Python programming.
