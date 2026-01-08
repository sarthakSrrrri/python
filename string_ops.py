haystack = "sadbutsad"
needle = "sad"

if needle == "":
    print("needle is empty")

for i in range(0, len(haystack)):
    for j in range(0,len(needle)):
        if haystack[i+j]!= needle[j]:
            break
        if j == len(needle) - 1:
            print(i)
          

