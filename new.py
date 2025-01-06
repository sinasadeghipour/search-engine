import os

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

class Search:
    def __init__(self, folder_path):
        self.inverted_index = InvertedIndex()
        self.inverted_index.build_index(folder_path)
        self.must_have = []
        self.plus_words = []
        self.minus_words = []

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
