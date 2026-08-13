roll = "1024170204"
digits = [int(char) for char in roll if char.isdigit()]
L = [d * 10 for d in digits]
print("i. Original L:", L)
print("Adding elements:")
print("Current L:", L)
L.append(12)
print("After append(100):", L)
L.insert(3, 43)
print("After insert(3, 55):", L)
print(" Removing elements:")
print("Current L:", L)
L.remove(10)
print("After remove(20):", L)
removed = L.pop(5)
print(f" After pop(5) (removed {removed}):", L)
print(" Sorting:")
L_asc = L.copy()
L_asc.sort()
print("Ascending order:", L_asc)
L_desc = L.copy()
L_desc.sort(reverse=True)
print("Descending order:", L_desc)
print("First three elements:", L[:3])  
print("Last three elements:", L[-3:])
print("\nvi. Elements greater than average:")
average = sum(L) / len(L)
print(f"Average of L: {average:.2f}")
greater_than_avg = [x for x in L if x > average]
print("Elements > average:", greater_than_avg)


#ques2
scores = tuple(L[:8])
print("Highest score:", max(scores), "at index:", scores.index(max(scores)))
print("Lowest score:", min(scores), "appears", scores.count(min(scores)), "times")
reversed_scores = list(scores[::-1])
print("Reversed tuple as list:", reversed_scores)
user_score = int(input("Enter a score to search: "))
if user_score in scores:
    print("First occurrence at index:", scores.index(user_score))
else:
    print("Score not present in tuple")
try:
    scores[0] = 100
except TypeError as e:
    print("Error:", e)
first, second, *remaining = scores
print("First:", first, "Second:", second, "Remaining:", remaining)

#ques3
import random
random.seed(2026)
numbers = [random.randint(100, 900) for _ in range(100)]
odd_count = sum(1 for num in numbers if num % 2 != 0)
print("Odd numbers count:", odd_count)
even_count = sum(1 for num in numbers if num % 2 == 0)
print("Even numbers count:", even_count)
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
prime_list = [num for num in numbers if is_prime(num)]
print("Prime numbers count:", len(prime_list))
print("Prime numbers list:", prime_list)
from collections import Counter
freq = Counter(numbers)
most_common_num, most_common_count = freq.most_common(1)[0]
print("Most frequent number:", most_common_num, "occurs", most_common_count, "times")

#ques4
roll_digits = [1, 0, 2, 4, 1, 7, 0, 0]
A = {d * 7 for d in roll_digits}
B = {d * 9 for d in roll_digits}
print("Set A:", A)
print("Set B:", B)
union_AB = A.union(B)
print("Union of A and B:", union_AB)
intersection_AB = A.intersection(B)
print("Intersection of A and B:", intersection_AB)
diff_A_B = A.difference(B)
diff_B_A = B.difference(A)
print("A - B:", diff_A_B)
print("B - A:", diff_B_A)
print("Difference removes elements from one set, symmetric difference removes elements from both sets and keeps only unique ones")
sym_diff = A.symmetric_difference(B)
print("Symmetric difference of A and B:", sym_diff)
print("Is A subset of B?", A.issubset(B))
print("Is B superset of A?", B.issuperset(A))
X = int(input("Enter a value to remove from set A: "))
A.discard(X)
print("Set A after discard:", A)
print("discard() is safer than remove() because it doesn't raise an error if the element doesn't exist")


#ques5
my_dict = {
    "name": "Charvi",
    "roll_no": "1024170071",
    "branch": "Computer Science",
    "age": 21,
    "city": "Himachal pradesh"
}
my_dict["location"] = my_dict.pop("city")
print("After renaming city to location:", my_dict)
my_dict["cgpa"] = 8.59
print("After adding cgpa:", my_dict)
my_dict["age"] = my_dict["age"] + 1
print("After increasing age:", my_dict)
dict_copy1 = my_dict.copy()
dict_copy2 = my_dict.copy()
removed_value = dict_copy1.pop("branch")
print("Using pop() - removed branch with value:", removed_value, "and dictionary becomes:", dict_copy1)
del dict_copy2["branch"]
print("Using del - dictionary becomes:", dict_copy2)
print("pop() returns the removed value while del just deletes the key without returning anything")
print("\nIterating over dictionary:")
for key, value in my_dict.items():
    print(key, "→", value)
if "email" in my_dict:
    print("Email:", my_dict["email"])
else:
    print("Email key not found, safe fallback message")
friend_dict = {
    "name": "Anvi Bhatia",
    "roll_no": "1024090072",
    "branch": "Mechatronics",
    "age": 21,
    "city": "delhi"
}
merged_dict = {**my_dict, **friend_dict}
print("Merged dictionary:", merged_dict)
print("When both dictionaries share a key, the second dictionary's value wins (overwrites the first)")
string_dict = {k: v for k, v in my_dict.items() if isinstance(v, str)}
print("Dictionary with only string values:", string_dict)
