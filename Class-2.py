"""
Develop a Python program to analyze the frequency of different elements in a dataset using the
Counter class from the collections module.
Consider a dataset containing the names of programming languages used by students in a
computer engineering class.
The program should:
1. Store programming language names in a list.
2. Count the frequency of each programming language.
3. Display the total number of observations.
4. Identify the most frequently used programming language.
5. Display the three most popular programming languages.
6. Calculate the percentage of each language in the dataset.
Concepts: Collections, Counter, dictionaries, lists, loops, and functions.
"""

# Import Counter from collections module
from collections import Counter

# List to store programming languages
languages = [
    "Python", "Java", "C++", "Python", "Java",
    "Python", "C", "Java", "Python", "C++",
    "JavaScript", "Python", "C", "Java", "Python",
    "C++", "JavaScript", "Python", "Java", "Python"
]


# Function to analyze programming language frequency
def analyze_data(languages):

    # Counting frequency of each language
    lang_count = Counter(languages)

    # Finding total number of observations
    total = len(languages)

    print("\nTotal Number of Observations:", total)

    # Displaying frequency of each language
    print("\nFrequency of Each Language:")

    for lang, freq in lang_count.items():
        print(lang, ":", freq)

    # Finding the most frequently used language
    topper = lang_count.most_common(1)

    print("\nMost Frequently Used Language:")
    print(topper[0][0], ":", topper[0][1])

    # Displaying top three popular languages
    print("\nTop Three Popular Languages:")

    for lang, freq in lang_count.most_common(3):
        print(lang, ":", freq)

    # Calculating percentage of each language
    print("\nPercentage of Each Language:")

    for lang, freq in lang_count.items():
        percentage = (freq / total) * 100
        print(lang, ":", round(percentage, 2), "%")


# Calling the function
analyze_data(languages)
