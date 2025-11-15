import math
from functools import reduce

'''
Code wars 7 Kyu problems solutions
'''
#No.1
#Funtion that takes two arrays and returns their average
'''
Brute force sloution.We loop throughboth arrays using range 
to pair values with the same indexes.
'''
def medium(arrs1,arrs2):
    final_arrs=[]
    #loop through each index position
    for arr in range(len(arrs1)):
            #extract values
            index_1 = arrs1[arr]
            index_2 = arrs2[arr]
            #add the values together
            sum = index_1 + index_2 
             #find average
            avg = sum//2  
            final_arrs.append(avg)
    return final_arrs
#test case
medium_1 = medium([1,2,3,4],[5,6,7,8])
print(medium_1)


#We refine our function using python inbuilt function {zip()}
def mediumArray(arrs1,arrs2):
      final_arrs = []
      #use zip method to pair the values with the same indexes
      for a,b in zip(arrs1,arrs2):
             #find average
            avg = (a + b )//2
            final_arrs.append(avg)#add the avg to final_arrs list
      return final_arrs
#test case
medium_1 = mediumArray([1,2,3,4],[5,6,7,8])
print(medium_1)

#----------------------------------------------------------------------------------------------

#No.2
#find the mean of arrays and return the sum 
'''
Find the mean
sum up the mean and return a single value
'''
#bare knukle solution
def sumAverage(arrs):
    #initailize total mean
    totalMean = 0
    #loop through the array with nested arrays
    for i in range(len(arrs)):
        innerArray = arrs[i]
        #looping through the inner arrays
        for j  in range(len(innerArray)):
            #initailize sum
             array_sum = 0
             #adding the values to get sums
             array_sum += innerArray[j]
             #finding mean of the nested arrays
             mean = array_sum / len(innerArray) 
             #finding total mean of nested arrays
             totalMean += mean
             #return a rounded off value
    return math.floor(totalMean)
#test case
sum_1 = sumAverage([[1,2,3],[4,5,6],[7,8,9]])
print(sum_1)
sum_2 = sumAverage([[3,4,1,3,5,1,4],[21,54,33,21,77]])
print(sum_2)

'''
use the map method to loop through the arrsy
this mehtod can be used either inline or first write a function which you later
use with the map method()
note:since am refining i decided to use inline which uses lambda
i also use the sum method()
'''
#refined solution
def sumAverage(arrs):
     #use map method toloop through the arrays as it sums the means
     mean = map(lambda inner: sum(inner)/len(inner), arrs)
     #sum of the different means
     sumed_mean = sum(mean)
     #return floored mean
     return math.floor(sumed_mean)

#test case
sum_1 = sumAverage([[1,2,3],[4,5,6],[7,8,9]])
print(sum_1)
sum_2 = sumAverage([[3,4,1,3,5,1,4],[21,54,33,21,77]])
print(sum_2)

#-----------------------------------------------------------------------------------------------
#No.3
'''
function that takes a two value array and returns 
 a  nested array(its nested [sumed values of x array] times)
'''
def expand(x):
    #use isinstance()method to check values of x
    a = isinstance(x[0],(int,float))
    b = isinstance(x[1],(int,float))
    #compare the values and excute the logic
    if a and b:
        sumed_index = x[0]+x[1]
    elif a and not b:
         sumed_index = x[0]
    elif b and not a:
         sumed_index = x[1]
    else:
         #return void if both values are strings
         return 'void'
    #return a nested array
    return [x] * sumed_index
#test case
expand_1 = expand(['a',3])
print(expand_1)
    
#--------------------------------------------------------------------------------------------
#No.4
'''
return the first non repeating char
1.Intialize an empty dictionary
2.Add the chars to the ditionary along with their count
3.Check which char has the least count and return it
'''
def firstNonRepeatingLetter(string):
   #initialize a dictionary
   charCount = {}
   #loop through the string 
   for char in string:
        #count chars
        if char in charCount:
            charCount[char] += 1
        else:
            charCount[char] = 1
   #check the first non repeating
   for char in string:
      if charCount[char] == 1:
           return f'{char.upper()} is the first non-repeating char'
   return f'NO non-repeating char in string'
#test case
nonRepeating_1 = firstNonRepeatingLetter('aabbcc')
print(nonRepeating_1)

#---------------------------------------------------------------------------------------
#No.5
'''
Return count of numbers bwtn target numbers while skipping any number with 5
inialize count
use range 
use an if satement to check if number is dividsable by 5 and skip it
count
retrun count
'''
def skip5(start,end):
    #intialize count
    numberCount = 0
    #check range of the two points
    for number in range(start,end+1):
        #skip all numbers with 5 in them
        if '5' not in str(number):
            #count all numbers in range
            numberCount += 1
    #return the count
    return f'Number count is {numberCount} without counting 5s'
count_1 = skip5(1,9)
print(count_1)

#------------------------------------------------------------------------------------------------------
#No.6
'''
return the samllest (value or index of the value) of an array according to output wanted
check for the result type asked for
check the array for smallest value and return the type
'''
def checkMinimum(arrs,string):
    #checking for smallest number
    smallest = min(arrs)
    #checking for string value
    if string == 'value':
         return f'Smallest value is {smallest}'
    elif string == 'index':
         return f'Smallest index is {arrs[smallest]}'
#Test cases
check_1 = checkMinimum([2,3,4,1,5],'value')
print(check_1)
check_2 = checkMinimum([2,3,4,1,5],'index')
print(check_2)

#--------------------------------------------------------------------------------------------
#No.7
'''
given a nested array:
Be rest assured that element [0] is always an array
Check if element[1] is an array, if it passes the check
return True and False if its not an array
1.check id element 2[1] is an arry(list) 
2.return the desired output
'''
def checkArray(arrs):
    #check if length of arrs is greater than 1
    if len(arrs) <= 1:
         return False
    #check if arrs[1] is a list
    b = isinstance(arrs[1],list) 
    #return output acording to checks on arrs[1]
    if b is True:
        return True
    return False
#test case
check_1 = checkArray([[1],[2]])
print(check_1)
check_2 = checkArray([[1]])
print(check_2)

#------------------------------------------------------------------------------------------
#No.8
'''
Given  dictionaries (first & last) with key value pairs and a first
and last name
replace the names with the values in the dictionaries that corespond
to the keys.
the keys are letters, values are aliases
check for the index[0] of the names, if its the same as the keys
replace the names with they values
'''
def replace(first,last):
    #dictionaries with aliases
    firstDictionary = {'A':'Alpha','B':'Beta','C':'Cache',}
    lastDictionary = {'P':'Pastense','K':'Katogo'}
    #intislize aliases
    newFirst = ''
    newLast =''
    #loop through dictionary keys 
    for key in firstDictionary:
        #check if key is same as first[0]
        if first[0] == key:
            #update real name with alias
            newFirst = firstDictionary.get(key)
    #check last dictionary
    for key in lastDictionary:
        if last[0] == key:
            newLast = lastDictionary.get(key)
    #append both aliases
    return f'{newFirst} {newLast}'
#test case
replace_1 = replace('Agaba','Kato')
print(replace_1)

#---------------------------------------------------------------------------------------------
#No.9
'''
Given a muilt line sting, in the string there is a car shown as O=''O
the other cars are shown as X. they all move in the same direction
our car "O=''o" is moving fast and will crash if there is any other
car infront of it
________________________________
examples of True
0=''o X                                                                                 
X             0=''o          X   
X  X   XX  O=''oX
________________________________
examples of False
    O=''o
XO=''o
xxxxxxxxxxxxxxxxxxx
'''
def crashingCar(string):
   car ="O=''o"
   # find length of car
   carLength = len(car)
   #split the lines in a muilt-lined string
   lines = string.splitlines()
   #loop through the spilt lines
   for line in lines:
       #find car in the line
       index = line.find(car)
       #check if there is another car infront of ours
       if index != -1:
            crash = line[index+carLength:]
            if 'X' in crash:
                return True
            else:
                #no car infront of ours
                return False
    #if string empty
   return False
#test case
string_1 = '''X  XXXX
              O=''o X    XX
              X X  X''' 
crash_1 = crashingCar(string_1)
print(crash_1)

#------------------------------------------------------------------------------------------
#No.10
'''
Variable x has three posible values (a,b,c) and wish to assign x 
a value other than its current one
f(a) = b
f(b) = c
f(c) = a
________________________________________________
f(x=10, a=10, b=20, c=100) returns 20
f(x=20, a=10, b=20, c=100) returns 100
f(x=100, a=10, b=20, c=100) returns 10
'''
def values(x,a,b,c):
    #check value of x
    if x == a:
        return b
    elif x == b:
        return c 
    else:
        return a
#test cases
value_1 = values(x=10,a=10,b=20,c=100)
print(value_1)
value_2 = values(x=20,a=10,b=20,c=100)
print(value_2)
value_3 = values(x=100,a=10,b=20,c=100)
print(value_3)

#----------------------------------------------------------------------------------------------------
#No.11
'''
A function that returns the center of a two dimensional array
Function should return nil if no center
__________________________________
[[1,2,3],[4,5,6],[7,8,9]]
[
[1 2 3]
[4 5 6]
[7 8 9]
        ]
loop through the array till you find the middle row,column element
'''
def center(arrs):
    middle_row = len(arrs)//2
    middle_col = len(arrs[0])//2
    for arr in range(len(arrs)):
        for number in range(len(arrs[arr])):
            if arr == middle_row and number == middle_col:
                return arrs[arr][number]
    return 'Nil'
center_1 = center([[1,2,3],[4,5,6],[7,8,9]])
print(center_1)
center_2 = center([[1,2,3]])
print(center_2)
center_3 = center([[42]])
print(center_3)
center_4 = center([[42,10]])
print(center_4)
center_5 = center([[],[]])
print(center_5)

#-------------------------------------------------------------------------------------------
#No.12
'''
Create a Greatest common divisor matrix and calculate the average of all values
1. calculate the GCD matrix
2. count all values ( use len() to save memory instead of brute force counting)
3. sum all the values in the matrix
4. find the average
5. round off the average to 3 demical places
.
'''
def gcd_matrix(a,b):
    #initialize matrix
    matrix = []
    #loop through array a:
    for number_a in a:
        row = []
        #loop through array and use number_a and number_b to find gcd
        for number_b in b:
            gcdValue = math.gcd(number_a,number_b)
            #append gcdValue to array row
            row.append(gcdValue)
        #append array row to array matrix
        matrix.append(row)
    # inotoalize sum of the numbers in the matrix
    totalSum = 0
    #calculate length of matrix
    matrixLength = len(matrix) * len(matrix[0])
    #loop through array matrix
    for row in matrix:
        #loop through all nested arrays in matrix
        for number in row:
            #sum up the numbers in all nested arrays
            totalSum += number
        #calculate average
        average = totalSum / matrixLength
        #round the average to desired decial places
        roundedeAverage = round(average,3)
    return roundedeAverage
#test cases
gridAverage_1 = gcd_matrix([1,2,3],[4,5,6])
print(gridAverage_1)
        
#----------------------------------------------------------------------------------
#No.13
'''
Return the lowest value in a string of temperature values separated by a space 
character
1.split the srting
2.loop through the string and change each value's data type
3.use min mrthod to look for smallest value
'''
def lowestValue(string):
    #split the string
    new_string = string.split()
    #initialize new list
    numbers = []
    #loop through the string
    for number in new_string:
        #append changed data types
        numbers.append(int(number))
        #use min to find lowest
        minimumNumber = min(numbers)
    return f'The lowest temperature value is: {minimumNumber}'
#test case
lowestValue_1 = lowestValue('23 5  10 87 11')
print(lowestValue_1)

#-----------------------------------------------------------------------------------------
#No.14
'''
Given a sting of interger temperature values, create a function that
returns the closet value to 0 or 0 if string is empty
1.check if sting is empty
2.split the sting
3.intialize a new dictionary
4.loop through the split srting
5.change data type of the intergers
6. add the intergers and their abs to the dictionary
7.find min in the abs values
8.intialize a new list
9.append all values with min abs
10.loop through the list and return the one > 0
'''
def close_to_zero(string):
    #check if string is empty
    if string =='':
        return 0
    #break/split the string
    newString = string.split()
    #intialize a new dictionary
    tempDictionary = {}
    #loop through newString
    for tempValue in newString:
        #change values data type
        numTempValues = int(tempValue)
        # add temp values and abs values to dictionary
        tempDictionary[numTempValues] = abs(numTempValues)
        #find min in the abs values
        smallestValues = min(tempDictionary.values())
        #intialize a new list
        smallest_abs_values = []
        #loop through dictionary
        for temp, absValues in tempDictionary.items():
            #check for smallest values
            if absValues == smallestValues:
                #add them to list with smallest values
                smallest_abs_values.append(temp)
        #loop through smallest value list
        for smallest in smallest_abs_values:
            #check if smallest is >0
            if smallest > 0:
                return smallest
    #return 1st element if no element > 0 in smallest value list
    return smallest_abs_values[0]
#test cases
test_1 = close_to_zero('1 2 -3')
print(test_1)
test_2 = close_to_zero('2 2 1 1')
print(test_2)
test_3 = close_to_zero('0 -1 2')
print(test_3)
test_4 = close_to_zero('-2 -2 -1 -1')
print(test_4)

#-----------------------------------------------------------------------------------------------
#No.15
'''
find abs of sum
add two arguments together
run the format method
'''
def absSum(num1,num2):
    #find sum
    sum = num1+num2
    #return  binary of sum
    return format(sum,'b')
#test case
sum_1 = absSum(2,11)
print(sum_1)

#----------------------------------------------------------------------------------------------
#No.16
'''
time complexity
given interger N return largest interger K such that 3(power)K < N
3^K < N
'''
def maxK(n):
    #check if n is not negative
    if n <= 1:
        return 'None'
    #find k
    k = math.floor((math.log(n))/(math.log(3)))
    #check if 3(power)k is equal to given number
    if 3^k == n:
        #if so subtract one from k
        return k-1
    else:
        #return largest interger k
        return k
#test cases
max_1 = maxK(3)
print(max_1)

#-------------------------------------------------------------------------------------
#No.17
'''
write a function (pofi) that returns i to the power of a given non-negative interger
in its simplest form
This about repeatitons[north,east,south,west],[days of the week],[months of the year]
'''
def pofi(n):
    #find reminder 
    reminder = n%4
    #check if reminder is is in range
    if reminder == 0:
        return '1'
    elif reminder == 1:
        return 'i'
    elif reminder == 2:
        return '-1'
    else:
        return '-i'
#test case
pofi_1 = pofi(2)
print(pofi_1)

#----------------------------------------------------------------------------------------
#No.18
'''
find vertex of of the parabola
'''
def getVertex(a,b,c):
    #check if a is not zero
    if a == 0:
        return 'Try another value for a'
    #find h
    h = -b/(2*a)
    #find k
    k = a*h**2 + b*h + c
    return [h,k]
#test case
vertex_1 = getVertex(2,-8,6)
print(vertex_1)

#-------------------------------------------------------------------------------------
#No.19
'''
remove all vowels from string
steps:
create sample
create new string
check if chars not in both samples and string
append those chars to the new string
return new string
'''
def removeVowels(string):
    #sample to delete
    sample = 'aeiouAEIOU'
    #initialize a new string
    newString = ''
    #loop through the string
    for char in string:
        #check if charnot in sample
        if char not in sample:
            #add the chars not in sample to new string
            newString += char
    return newString
#test case
string_1 = removeVowels('This website is for losers')
print(string_1)
string_2 = removeVowels('This wEbsite is for lOsers')
print(string_2)

#Method 2
#use str.translate() method
sample = 'aeiou'
string = 'This website is for losers'
newString = string.translate(str.maketrans('','',sample))
print(newString)

#-----------------------------------------------------------------------------------
#No.20
'''
Return count of vowels in a srting
steps:
iinitilaize count
make sample
loop throught the string
check if sample in string
make count of char vowels
return count
'''
def vowelCount(string):
    #initialize count
    count = 0
    #sampl to count
    sample = 'aeiouAEIOU'
    #loop through string
    for char in string:
        #check if char in sample
        if char in sample:
            #count occurances
            count +=1
    return count
#test case
testCase_1 = vowelCount('This website is for losers')
print(testCase_1)

#use lambda and filter
def vowelCount(string):
    vowels = 'aeiouAEIOU'
    vowelNumber = len(list(filter(lambda char :char in vowels,string)))
    return vowelNumber
testCase_1 = vowelCount('This website is for losers')
print(testCase_1)

#------------------------------------------------------------------------------------
#No.21
'''
return ascending order of numbers
'''
def ascendingOrder(string):
    #use sorted() to sort string elements
    newOrder = sorted(string)
    #use join() to make string 
    return ''.join(newOrder)
#testcase
testCase_1 = ascendingOrder('839172645')
print(testCase_1)

#-----------------------------------------------------------------------------------
#No.22
'''
return descending order
'''
def descendingOrder(string):
    #use sorted(datatype,reverse=True to arrange elements
    newOrder = sorted(string,reverse=True)
    #use join() to make string 
    return ''.join(newOrder)
#test case
testCase_1 = descendingOrder('839172645')
print(testCase_1)

#------------------------------------------------------------------------------------
#23
'''
return a string of highest and lowest
find min
find max
add them to an empty string
return the string
'''
def newString(string):
    #remove spaces between chars
    spiltString = string.split(' ')
    #initialize a new string
    new = ''
    #find smallest
    smallest = min(spiltString)
    #find biggest
    biggest = max(spiltString)
    #add to the new string
    new = biggest +" "+ smallest
    return new
#test cases
testCase_1 = newString('1 2 3 4 5')
print(testCase_1)
testCase_2 = newString('1 2 -3 4 5')
print(testCase_2)

#----------------------------------------------------------------------------------------
#No.24
'''
return the square of each digit in a given int
steps:
trun int into a string
intialize anew string
loop through the interger string
change data type to carry out comptutions
square each number
add the numbers to the new string
'''
def squareNumber(num):
    #turn interger to string
    intergerString = str(num)
    #intialize a new string
    resultString =''
    #loop through the string
    for number in intergerString:
        #find square
        product = int(number)**2
        #turn it back into a string
        resultString += str(product)
    return resultString
#test case
testCase1 = squareNumber(123)
print(testCase1)

#-------------------------------------------------------------------------------------------
#No.25
'''
Class user with withdraw, check, depoist to manage a users money transfers
-------------------------------------------------------------------
withdraw method
1.subtracts withdrawn amount from user's balance
2.raises a value error if balance is less than amount to withdraw
3.returns users's new balace after the withdraw
------------------------------------------------------------------
check method
1.transfers amount from issuer to user
2.raise a value error if issuer doesnt have an account
3.raise a value error if issuer's balance is less than amount intended to send
4.retrun both issuer and user's balance and names respectively
----------------------------------------------------------------------
depoist method
1.add depoisted amount to user's balance
2.return user's balance
'''
class User:
    #attributes
    def __init__(self,name,balance,checkingAccount):
        self.name = name
        self.balance = balance
        self.checkingAccount = checkingAccount

    #withdraw method
    def withdraw(self,amount):
        #check if user has enough balance
        if self.balance < amount:
            #if not raise an error
            raise ValueError('Overdraw')
        else:
            #if passed deduct the withdrawn amount from the balance
            self.balance -= amount
            #show user balance
            return f'{self.name} has {self.balance} available'
        
    #check method  
    def check(self,issuer,amount):
        #check if issuer has an account
        if issuer.checkingAccount == False:
            raise ValueError('No Account')
        #check if issuer has enough balance on his account
        if issuer.balance < amount:
            raise ValueError('Bad Check')
        #deduct sent amount from issuer balance
        issuer.balance -= amount
        #add amount to user's balance
        self.balance += amount
        #show  both their balances respectirvely
        return f'{self.name} has {self.balance} available \n{issuer.name} has {issuer.balance} available'
    
    #deposit method
    def deposit(self,amount):
        #add user's balance to deposited amount
        self.balance += amount
        return f'{self.name} has {self.balance} available'
    
#test cases
testCase1 = User('Alice',100,True)
testCase2 = User('Bod',50,True)
print(testCase1.withdraw(20))
print(testCase2.check(testCase1,20))

#--------------------------------------------------------------------------------------------
#No.26
'''
craete class Block
artributess:
    length
    width
    height
methods:
    1.getWidth():
        return width of block
    2.getLength():
        return length of block
    3.getHeight():
        return height of block
    4.getVolume(width,length,height):
        get volume of block
        return volume
    5.getSurfaceArea():
        get surface area = 2(lw)+ 2(wh)+2(hl)
        return surfaace area
'''

class Block:
    #attributes
    def __init__(self,length,width,height):
        self.length = length
        self.width = width
        self.height = height
    #width method
    def getWidth(self):
        return f'Block has a width of {self.width}'
    
    def getLength(self):
        return f'Block has a length of {self.length}'
    
    def getHeight(self):
        return f'Block has a height of {self.height}'
    
    def getVolume(self):
        vol = (self.length)*(self.width)*(self.height)
        return f'Volume of the Block is {vol}'

    def getSurfaceArea(self):
        surface_area = 2*(self.length*self.width) + 2*(self.width*self.height) +2*(self.height*self.length)
        return f'Surface Area of the Block is {surface_area}'
    
testCase1 = Block(2,4,6)
print(testCase1.getVolume())
print(testCase1.getSurfaceArea())

#-------------------------------------------------------------------------------------
#No.27
'''
Sort a list in the most in efficient way possible /BubbleSort
given a list compare individual indexes against eachother as we shift thwm based
on which one is bigger than the other
[5,8,3,1] ==> comapare index[0] with index [1] (check if 5 is bigger than 8
in this case five is smaller so we dont swap,we move on to index[1] and index[3]
so here we see that 8 is bigger than 3 so we push 8 further and bring 13 closer)
'''
def inefficentSearch(list):
    #find list length
    listLength = len(list)
    #loop through list to check number of sorting to do
    for sorting in range(listLength):
        #check if interchanged
        swapped = False
        #loop through the list comparing indexes against eachother
        for index in range(0,listLength-sorting-1):
            if list[index] > list[index+1]:
                list[index],list[index+1] = list[index+1],list[index]
                #check if interchanged
                swapped = True
        #if no interchanging then list is already sorted
        if not swapped :
            break
    #return sorted list
    return list
#test case
testCase1 = inefficentSearch([8,4,1,9,2,5,3,7,6])
print(testCase1)

#----------------------------------------------------------------------------------
#No.28
'''
check if a list is sorted either, asccending /descending or not sorted at all
we have to compare the indexes one by one against eachother
and then we return a result acoording to the checks
'''
def checkList(list):
    listLength = len(list)
    for index in range(listLength-1):
        if list[index] < list[index+1]:
           result = 'Yes, Ascending'
           break
        elif list[index] > list[index+1]:
            result = 'Yes, Descending'
            break
    for index in range(listLength-1):
        if result == 'Yes, Ascending' and list[index] > list[index+1]:
            return 'No'
        elif result == 'Yes, Descending' and list[index] < list[index+1]:
            return 'No'
    return result
        
testCase1= checkList([1,2,3,4,5,6])
print(testCase1)
testCase2= checkList([6,5,4,3,2,1])
print(testCase2)
testCase3= checkList([6,1,5,3,2,4])
print(testCase3)



          