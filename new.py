import os

folder_path = r'C:\Users\itssi\PycharmProjects\proj2\ui-ds-02-project01-searchengine-sinasadeghipour\EnglishData'
search_word = input()

for filename in os.listdir(folder_path):
    file_path = os.path.join(folder_path, filename)
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()
        if search_word in content:
             print(filename)
