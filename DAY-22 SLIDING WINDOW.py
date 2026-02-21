#                      SLIDING WINDOW

# IT IS A TECHNIQUE USED TO SOLVE SUBARRAY, SUBSTRING, CONTINUES AND CONSECUTIVES
# IT MAINTAINS A ARNGE OF WINDOW USING POINTERS
# LEFT POINTER, RIGHT POINTER

#                      TYPES:

# FIXED SIZE WINDOW LEFT RIGHT POINTERS WILL STATIC
# VARIABLE SIZE WINDOW POINTER SIZE IS DYNAMIC


# write a code to get the maximum size of a substring which has vowels-list, where window size is constant-3
# write a code to print longest unique sub-string without repeating chars
# write a code to print the no.of sub-strings in the given string using sliding window static range.








# write a code to get the maximum size of a substring which has
# vowels-list, where window size is constant-3 

# follow notes  for algorithm

'''def max_vowels(s,k):
    vowels="aeiouAEIOU"
    count=0
    for i in range(k):
        if s[i] in vowels:
            count+=1
    max_count=count
    for i in range(k,len(s)):
        if s[i] in vowels:
            count+=1
        if s[i-k] in vowels:
            count-=1
        max_count=max(max_count,count)
    return max_count
               
s=input("Enter a String:")
k=int(input("Enter Window Size:"))
print("Maximum Vowels Sub-String Size is:",max_vowels(s,k))'''


# write a code to print longest unique sub-string without repeating chars

# follow notes for algorithm

'''def lst(s):
    left=max_len=start=0
    seen={}
    for right in range(len(s)):
        if s[right] in seen and seen[s[right]]>=left:
            left=seen[s[right]]+1 # duplicate value
        seen[s[right]]=right # update value
        current_len=right-left+1
        if current_len>max_len: # checks value
            max_len=current_len
            start=left
    return s[start:start+max_len]

s=input("Enter a String:")
print("Longest Unique Sub-String:",lst(s))'''


# write a code to print the no.of sub-strings in the given string 
# using sliding window static range.

'''def count_most(s,k):
    left,count=0,0
    freq={}
    for right in range(len(s)):
        freq[s[right]]=freq.get(s[right],0)+1
        while len(freq)>k:
            freq[s[left]]-=1
            if freq[s[left]]==0:
                del freq[s[left]] 
            left+=1
        count += (right-left+1)
    return count
        
s=input("Enter a String:")     
k=int(input("Enter a size of Slide:"))
result=count_most(s,k)
print("Count of Sub-Strings with atmost:",k,"Distinct Chars:",result)'''


# write a code to print 