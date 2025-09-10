text = "AI is the future. AI will transform the world. The future belongs to AI."

# Step 1: Clean text
clean_text = text.lower().replace(".", "")

# Step 2: Split into words
words = clean_text.split()

# Step 3: Count word frequencies
freq = {}
for word in words:
    freq[word] = freq.get(word, 0) + 1

# Step 4: Print results
for word, count in freq.items():
    print(word, ":", count)
