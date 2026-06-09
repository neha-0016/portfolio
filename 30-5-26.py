string= "11100000100110001111"
count=0
maxi=0
for char in string:
    if(char=="1"):
        count+=1
        maxi=max(maxi,count)
    else:
            count=0
print(maxi,end=" ")
