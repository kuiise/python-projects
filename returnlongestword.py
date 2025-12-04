def long_words(words):
    #check placement of list when it runs
    words = ["apple", "banana", "cherry", "date"]
    word = ""
    for w in words:
        if w > word:
            word = w
        
    
    print(word)