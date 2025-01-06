import os

folder_path = r'C:\Users\itssi\PycharmProjects\proj2\ui-ds-02-project01-searchengine-sinasadeghipour\EnglishData'
def clean_text(text):
    cleaned_text = ""
    for char in text:
        if char.isalpha() or char.isspace() or char.isalnum():
            cleaned_text += char
    return cleaned_text

search_word = input()

for filename in os.listdir(folder_path):
    file_path = os.path.join(folder_path, filename)
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()
        cleaned_content = clean_text(content)
        words = cleaned_content.split()
        if search_word in words:
             print(filename)
