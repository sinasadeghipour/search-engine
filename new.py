import os


def clean_text(text):
    cleaned_text = ""
    for char in text:
        if char.isalpha() or char.isspace() or char.isalnum():
            cleaned_text += char
        else:
            cleaned_text += " "
    return cleaned_text


def validate_input(search_query):
    seen_words = set()
    for word in search_query:
        if not (word.isalpha() or word.isalnum() or (word.startswith('+') and word[1:].isalnum()) or (
                word.startswith('-') and word[1:].isalnum())):
            raise ValueError("Invalid Input")

        if word.startswith('+'):
            word_core = word[1:]
        elif word.startswith('-'):
            word_core = word[1:]
        else:
            word_core = word
        if word_core in seen_words:
            raise ValueError("Logical Error")

        seen_words.add(word_core)


inverted_index = {}
folder_path = r'C:\Users\itssi\PycharmProjects\proj2\ui-ds-02-project01-searchengine-sinasadeghipour\EnglishData'
for filename in os.listdir(folder_path):
    file_path = os.path.join(folder_path, filename)
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read().lower()
        cleaned_content = clean_text(content)
        words = cleaned_content.split()
        for word in words:
            if word not in inverted_index:
                inverted_index[word] = {}
            inverted_index[word][filename] = True

search_query = input().lower().strip().split()

try:
    validate_input(search_query)
except ValueError as e:
    print(e)
    exit()

must_have = []
plus_words = []
minus_words = []
for word in search_query:
    if word.startswith('+'):
        plus_words.append(word[1:])
    elif word.startswith('-'):
        minus_words.append(word[1:])
    else:
        must_have.append(word)

must_have_docs = None
for word in must_have:
    if word in inverted_index:
        if must_have_docs is None:
            must_have_docs = set(inverted_index[word].keys())
        else:
            must_have_docs &= set(inverted_index[word].keys())

if must_have_docs:
    files_to_check = set(must_have_docs)
    plus_docs = set()
    for word in plus_words:
        if word in inverted_index:
            plus_docs |= set(inverted_index[word].keys())

    minus_docs = set()
    for word in minus_words:
        if word in inverted_index:
            minus_docs |= set(inverted_index[word].keys())

    final_docs = files_to_check
    if plus_docs:
        final_docs &= plus_docs
    final_docs -= minus_docs

    if final_docs:
        print(len(final_docs))
        sorted_docs = sorted(final_docs)
        for doc in sorted_docs:
            print(doc)
    else:
        print("No Match Found")
else:
    print("No Match Found")
