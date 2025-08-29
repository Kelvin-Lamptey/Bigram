import random
import time

corpus = open('corpus_large.txt', 'r', encoding='utf-8')

successor_dict = {}
window = []

for line in corpus:
    for word in line.split():
        window.append(word.strip(".;,-“’”:?—‘!()_").lower())

        if len(window) == 2:
            if window[0] not in successor_dict:
                successor_dict[window[0]] = [window[1]]
            else:
                successor_dict[window[0]].append(window[1])
            window.pop(0)


word = input("Enter a word: ")
for _ in range(100):
    if word not in successor_dict:  # backoff if no next word
        word = random.choice(list(successor_dict.keys()))
    word = random.choice(successor_dict[word])
    print(word, end=" ", flush=True)
    time.sleep(random.random()*0.8)
print(".")



