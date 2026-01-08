# saarthhakaka
def str_ops(s1: str):
    li = []
    count = 0
    count_dict = {} # to count the number of element
    if len(s1) < 2:
        print("Lenght of string alredy less than 2")
   
    for i in range(0,len(s1)): 
     
        if s1[i] in count_dict:
            count = count + 1
            count_dict.update({s1[i] : count})
            # li.append(s1[i])
        if s1[i] not in count_dict:
            li.append(s1[i])

    print(count_dict)
    print(li)
        
str_ops("saarthhakaka")
        