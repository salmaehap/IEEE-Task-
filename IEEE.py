def repeatLetters(word,num):
    new_string=""
    if(word==""or type(word)is not str or num<1 or type(num)is not int):
       raise ValueError
    else:
        for ch in word:
         new_string=new_string+ch*num 
    return new_string

new= repeatLetters("hi",3)
print(new)