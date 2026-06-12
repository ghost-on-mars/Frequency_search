#march 2, 2026
datalist=[]
uniqueitemslist=[]
occurencelist=[]
finallist=[]
counter=0
counter2=0
data=open('data1.txt','r')
datalist=((data.read().strip(' '))).split('\n')
data.close() #is this neccassary????

#this is to get each unique item in the data
for i in range(len(datalist)):
    currentitem = datalist[counter].replace(' ', '') #sets currentitem to the current item in datalist and removes any spaces
    if currentitem not in uniqueitemslist and currentitem != '': #only adds it to occurencelist if its not in uniqueitemslist already (aka if its the first occurence of it)
        uniqueitemslist.append(currentitem) #adds currentitem to the uniqueitemslist
        occurencelist.append([0]) #adds a sublist with 0 to the occurence list for later
    counter+=1

#to find the frequency of the items
for i in range(len(uniqueitemslist)): #repeats for the length of uniqueitemslist aka the item of unique items from the data
    counter=0 #resets it
    for i in range(len(datalist)): #repeats to check the whole list for the currentitem
        currentitem=datalist[counter].replace(' ', '') #sets the current item to the item in the data lost
        if currentitem == uniqueitemslist[counter2]: #if the current item in the datalist is the current one in the uniqueitemslist
            occurencelist[counter2][0]+=1 #it changes the item in the occurence list up by 1
            #so it searches the whole list and if the current item its looking for shows up it adds 1 to the number of occurences
        counter+=1
    occurencelist[counter2].append((uniqueitemslist[counter2])) #adds the item to the current sublist after the amount of times it occured
    counter2+=1 #sets the counter up by one onve its done checking the whole list for it

counter=0 #resets the counter
occurencelist.sort(reverse=True) #sorts it
ties=occurencelist[counter]#sets ties to the first sublist in occurence list to start off

for i in range(len(occurencelist)-1):
    if occurencelist[counter][0]==occurencelist[counter+1][0]: #if the first item in current sublist (aka the frequency) is the same as the frequency of the next item
        ties.append(occurencelist[counter+1][1]) #adds the item to the ties. so it would be frequency, first item, second item   
    else: #if its not a tie    
        finallist.append(ties) #just adds ties to the final list
        ties=occurencelist[counter+1] #it changes ties to the next one
    counter+=1
finallist.append(ties) #does the final one

def inputloop(): 
    try:
        n=int(input('find the item with the _ highest frequency (to find the most frequent item enter 1, second most frequent enter 2, etc) '))
    except ValueError: #if its not an int
        print('thats not a number, please try again')
        inputloop()
    if int(n) not in range(1, len(finallist)+1): #if its not in teh range of frequencies (ex: if there were only 2 different frequencies and you wanted to find the 3rd most frequent)
        print('out of range. please type a item from 1 to', len(finallist))
        inputloop()

    n=str(n) #converts it to a string for now
    if n[len(n)-1]== '1': #if the last character of n is 1
        suffix='st'
    elif n[len(n)-1]=='2':
        suffix='nd'
    elif n[len(n)-1]=='3':
        suffix='rd'
    else:
        suffix='th'
    if 10<int(n)<20:#if its in the teens it changes the suffix to th, so it doesnt say 11st or 13rd for example
        suffix='th'

    n=int(n) #converts it back to an int
    n-=1
    frq=str(finallist[n][0]) #frequency is the first character of the n list
    #print(finallist)

    if len(finallist[n])>2: #this is just for if there are multiple items (aka a tie) so the grammar is correct.
        plur=['s','were ']
        nums=str(str(finallist[n][1:len(finallist[n])-1])).replace('[','').replace(']','').replace("'", "")
        nums=(nums+' and ' + finallist[n][len(finallist[n])-1])#nums[len(nums)-1]) #plus the last one
    else:
        plur=['','was ']
        nums=str(finallist[n][1])

    print('\nthe item'+plur[0]+' with the '+str(n+1)+suffix+' highest frequency ' + plur[1]+ nums + ', occuring '+ frq + ' times')
    inputloop() #repeats so you can find 
inputloop()

#the data i used to test with each item being on its own line
'''hello 
hi 
2144235 
        1 
b 
 !!!??FE#32eg43fv'''

'''23 
23 
23 
23 
15 
15
 15
  15 
  6 
6 
6
          eskjghls'''

'''  1 
2 
2
      2 
3 
3
4
5'''