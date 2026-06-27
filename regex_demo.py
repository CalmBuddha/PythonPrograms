
# Regular Expression: https://drive.google.com/file/d/12lIw54Ztl2y-Sw9Gb7kj2JkHjD-s56X2/view?usp=sharing
# Regular Expression Functions: https://drive.google.com/file/d/1OdH9V3VZEMIHI2Y7a2obiUPJnRkDrYJ_/view?usp=sharing
# Metacharacters and Special Sequences: https://drive.google.com/file/d/1RgAn0JEVvivZtr74kCwJsjC0OlDdX6EQ/view?usp=sharing

# A Regular Expression (RegEx) is a sequence of
# characters that defines a search pattern.

import re

print('\n1. ----------------------')

# Regex Metacharacters

text = "Hello 123 world_456! Price: $89.99, Date: 2024-09-03"

#  . -> Matches any single character (except newline)
print(re.findall(r'H.llo', text))   # Hello

#  ^ -> Matches the start of a string
print(re.findall(r'^H.llo', text))  # Hello

#  ? -> Matches 0 or 1 occurence
print(re.findall(r'colou?r', 'colour color'))   # colour, color

#  $ -> Matches the end of a string
print(re.findall(r'03$', text))  # 03

#  * -> Matches 0 or more repetitions
print(re.findall(r'wo.*!', text))

#  + -> Matches 1 or more repetitions
print(re.findall(r'\d+', text))

# {n} -> Matches exactly n repetitions
print(re.findall(r'\d{4}', text))

# {m,n} -> Matches between m and n repetitions
print(re.findall(r'\d{2,4}', text))

# [] -> Character set (match any one inside)
print(re.findall(r'[aeoui]', text))

# [^] -> Negated character set (match anything except)
print(re.findall(r'[^0-9]', text))

#  | -> OR operator
print(re.findall(r'Hello|world', text))

#  () -> Grouping
match = re.search(r'(\d+)', text)
print(match.group())

#  \ -> Escape character
print(re.findall(r'\$', text))


print('\n2. ----------------------')


# Special sequences (Shorthand metacharacters)

#  \d -> Digit (0–9)
print(re.findall(r'\d+', text))

#  \D -> Non-digit
print(re.findall(r'\D+', text))

#  \w -> Word character (letters, digits, _)
print(re.findall(r'\w+', text))

#  \w -> Non-word character
print(re.findall(r'\W+', text))

#  \s -> Whitespace
print(re.findall(r'\s', text))

#  \S -> Non whitespace
print(re.findall(r'\S+', text))

#  \b -> Word boundary
print(re.findall(r'\bcat\b', "A cat sat"))

#  \B -> Not a word boundary
print(re.findall(r'\B123', "A123B"))
print()


print('\n3. ----------------------')


# RegEx Functions

# compile() - Compiles a regular expression
# pattern into a pattern object.
p = re.compile('[a-e]')
print(p.findall('Hey, said Mr. Gibenson Stark'))
# ['e', 'a', 'd', 'b', 'e', 'a']

print()

# split() - Splits the string by the occurrences
# of a character or a pattern.
print(re.split(r'\s+', text))
# ['Hello', '123', 'world_456!', 'Price:', '$89.99,', 'Date:', '2024-09-03']

print()

# sub() - Replaces all occurrences of a character
# or pattern with a replacement string.
pattern = r'\d+'
replacement = 'XX'
text = 'There are 42 apples and 23 oranges.'
print(re.sub(pattern, replacement, text))

print()

# search() - Searches for the first match of a
# pattern in a string.
text = "Order number is 12345"
match = re.search(r"\d+", text)
print(match.group())  # 12345

print()

# escape() - Escapes all special regex characters in a string.
text = "Hello. How are you?"
pattern = re.escape("Hello.")   # Escapes the dot → "Hello\."
result = re.search(pattern, text)
print(result.group())  # Hello.
