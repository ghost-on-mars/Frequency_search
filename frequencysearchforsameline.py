datalist=[]
whatlist=[]
occurencelist=[]
finallist=[]
counter=0
counter2=0
data=open('data2.txt','r')
datalist=(data.readline().rstrip("\n")).split(' ')


data.close() #is this neccassary????
print(datalist)
#this is to get each uniwue item in the data
for i in range(len(datalist)):
    huh = datalist[counter] #sets huh to the current item in datalist
    if huh not in whatlist and huh != '':#only adds it to occurencelist if its not in whatlist already (aka if its the first occurence of it)
        whatlist.append(huh) #adds huh to the whatlist
        occurencelist.append([0]) #adds a sublist with 0 to the occurence list for later
    counter+=1

#to find the frequency of the items
for i in range(len(whatlist)): #repeats for the length of whatlist aka the item of unique items from the data
    counter=0 #resets it
    for i in range(len(datalist)): #repeats to check the whole list for the currentitem
        huh=datalist[counter]
        if huh == whatlist[counter2]: #if the current item in the datalist is the current one in the whatlist
            occurencelist[counter2][0]+=1 #it changes the item in the occurence list up by 1
        counter+=1
    occurencelist[counter2].append((whatlist[counter2])) #adds the item to the current sublist after the amount of times it occured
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
        print('thats not a item, please try again')
        inputloop()
    if int(n) not in range(1, len(finallist)+1): 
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

    print(finallist)

    if len(finallist[n])>2: #this is jsut for if there are multiple items (aka a tie) so the grammar is correct. if the length of the sublist in the n position is over 2 items, aka a tie
        plur=['s','were ']
        nums=str(str(finallist[n][1:len(finallist[n])-1])).replace('[','').replace(']','').replace("'", "")
        nums=(nums+' and ' + finallist[n][len(finallist[n])-1])#nums[len(nums)-1]) #plus the last one
    else:
        plur=['','was ']
        nums=str(finallist[n][1])

    print('the item'+plur[0]+' with the '+str(n+1)+suffix+' highest frequency ' + plur[1]+ nums + ', occuring '+ frq + ' times')
    inputloop() #repeats so you can find 
inputloop()
