def calculate_love_score(name1 , name2):
    #for true word counting inside this word, let name1 : tom and name2 : angela 
    combined_name = (name1 + name2).lower() #Eg: tomangela
    true_count = 0 
    love_count = 0
    for letter in combined_name:
        if letter in "true":
            true_count = true_count + 1  #true_count becomes 2 i.e. due to t and e 
            #inside the word tomangela while we compared this with the word true
        if letter in "love": #love_count becomes 3 due to the presence of l, o, e inside the word tomangela 
            love_count = love_count + 1

    love_score = str(true_count) + str(love_count)
    print(love_score)

calculate_love_score(name1 = "Tom", name2 = "Angela")

