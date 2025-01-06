import os
import json
import csv
import difflib

class TextCleaner:
    def clean_text(self, text):
        cleaned_text = ""
        for char in text:
            if char.isalpha() or char.isspace() or char.isalnum():
                cleaned_text += char
            else:
                cleaned_text += " "
        return cleaned_text

class InvertedIndex:
    def __init__(self):
        self.index = {}

    def build_index(self, folder_path):
        for filename in os.listdir(folder_path):
            file_path = os.path.join(folder_path, filename)
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read().lower()
                cleaned_content = TextCleaner().clean_text(content)
                words = cleaned_content.split()
                for word in words:
                    if word not in self.index:
                        self.index[word] = {}
                    self.index[word][filename] = True

    def get_docs_for_word(self, word):
        return self.index.get(word, {}).keys()

class AdvancedSearch:
    def __init__(self, folder_path):
        self.folder_path = folder_path

    def handle_advancec(self, search_query):
        print("Enter Advanced Search (Sentences Mode)")
        sentence_query = " ".join(search_query).replace("advancec", "").strip()
        if sentence_query:
            self.search_sentences(sentence_query)
        else:
            print("Please enter Search Query for Sentences")

    def handle_advanceb(self, search_query):
        print("Enter Advanced Search (File Format Mode)")
        sentence_query = " ".join(search_query).replace("advanceb", "").strip()
        if sentence_query:
            self.search_in_files(sentence_query)
        else:
            print("Please enter Search Query for File Formats")

    def handle_advancea(self, search_query):
        print("Enter Advanced Search (Fuzzy Search Mode)")
        fuzzy_query = " ".join(search_query).replace("advancea", "").strip()
        if fuzzy_query:
            self.fuzzy_search(fuzzy_query)
        else:
            print("Please enter Search Query for Fuzzy Search")

    def search_sentences(self, sentence_query):
        print(f"Searchin For : {sentence_query}")
        matching_files = []
        for filename in os.listdir(folder_path):
            file_path = os.path.join(folder_path, filename)
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read().lower()
                if sentence_query.lower() in content:
                    matching_files.append(filename)

        if matching_files:
            print(f"files found : {len(matching_files)}")
            for file in matching_files:
                print(file)
        else:
            print("No Match Found")

    def search_in_files(self, sentence_query):
        print(f"Searching for: {sentence_query}")
        matching_files = []
        for filename in os.listdir(self.folder_path):
            file_path = os.path.join(self.folder_path, filename)
            file_extension = filename.split('.')[-1].lower()

            content = ""
            if file_extension == 'json':
                with open(file_path, 'r', encoding='utf-8') as file:
                    try:
                        data = json.load(file)
                        content = json.dumps(data)
                    except json.JSONDecodeError:
                        continue
            elif file_extension == 'csv':
                with open(file_path, 'r', encoding='utf-8') as file:
                    reader = csv.reader(file)
                    content = "\n".join([", ".join(row) for row in reader])
            else:
                continue

            if sentence_query.lower() in content:
                matching_files.append(filename)

        if matching_files:
            print(f"Files found: {len(matching_files)}")
            for file in matching_files:
                print(file)
        else:
            print("No Match Found")

    def fuzzy_search(self, query):
        print(f"Performing Fuzzy Search for: {query}")
        matching_files = []
        for filename in os.listdir(self.folder_path):
            file_path = os.path.join(self.folder_path, filename)
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read().lower()
                words_in_file = content.split()

                file_contains_exact_query = query.lower() in content

                for word in words_in_file:
                    ratio = difflib.SequenceMatcher(None, word, query).ratio()
                    if ratio > 0.7:
                        if not file_contains_exact_query:
                            matching_files.append((filename, word, ratio))
                        break

        if matching_files:
            print(f"Files found: {len(matching_files)}")
            for file, word, ratio in matching_files:
                print(file, "=>", word)
        else:
            print("No Match Found")

class Search:
    def __init__(self, folder_path):
        self.inverted_index = InvertedIndex()
        self.inverted_index.build_index(folder_path)
        self.must_have = []
        self.plus_words = []
        self.minus_words = []
        self.advanced_search = AdvancedSearch(folder_path)

    def validate_input(self, search_query):
        seen_words = set()
        for word in search_query:
            if not (word.isalpha() or word.isalnum() or (word.startswith('+') and word[1:].isalnum()) or
                    (word.startswith('-') and word[1:].isalnum())):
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

    def process_query(self, search_query):
        for word in search_query:
            if word.startswith('+'):
                self.plus_words.append(word[1:])
            elif word.startswith('-'):
                self.minus_words.append(word[1:])
            else:
                self.must_have.append(word)

    def search(self, search_query):
        if 'advancec' in search_query:
            self.advanced_search.handle_advancec(search_query)
            return
        elif 'advanceb' in search_query:
            self.advanced_search.handle_advanceb(search_query)
            return
        elif 'advancea' in search_query:
            self.advanced_search.handle_advancea(search_query)
            return

        try:
            self.validate_input(search_query)
        except ValueError as e:
            print(e)
            return

        self.process_query(search_query)

        must_have_docs = None
        for word in self.must_have:
            if word in self.inverted_index.index:
                if must_have_docs is None:
                    must_have_docs = set(self.inverted_index.get_docs_for_word(word))
                else:
                    must_have_docs &= set(self.inverted_index.get_docs_for_word(word))

        if must_have_docs:
            files_to_check = set(must_have_docs)
            plus_docs = set()
            for word in self.plus_words:
                if word in self.inverted_index.index:
                    plus_docs |= set(self.inverted_index.get_docs_for_word(word))

            minus_docs = set()
            for word in self.minus_words:
                if word in self.inverted_index.index:
                    minus_docs |= set(self.inverted_index.get_docs_for_word(word))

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

folder_path = r'C:\Users\itssi\PycharmProjects\proj2\ui-ds-02-project01-searchengine-sinasadeghipour\EnglishData'
search_query = input().lower().strip().split()
search_engine = Search(folder_path)
search_engine.search(search_query)
