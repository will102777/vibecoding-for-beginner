rows = [(7,'book'),(9,'tea')]
def search(q):
    return [i for i,label in rows[:1] if q in label]
assert search('book') == [7]
actual = search('')
print('clear: expected [7, 9], observed',actual)
assert actual == [7,9]
