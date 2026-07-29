book = "pythono"
freq = {}
for ch in book:
    freq[ch] = freq.get(ch, 0) + 1
print(freq)