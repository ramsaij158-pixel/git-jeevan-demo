#ram=[]#empty list

#ram1=list([1])
#print(ram1)


#by using index we find the number of ram
#ram=[1,2,3,34,5,6,6,]
#print(ram[3])

#sai=[3.3,4.5,5,67,8,9,'True']
#slicing
#[star:stop:skip]
#print(sai[0:5:2])


#sai=[1,2,3,4,5,6,6,7,7,8,9]
#print(sai[-1:-7:-3])


#sai=[1,2,3,4,5,6,6,7,7,8,9]
#print(sai[0:5+3])

##sai=[1,2,3,4,5,6,6,7,7,8,9]
#print(sai[5:])

#sai=[1,2,3,4,5,6,6,7,7,8,9]
#print(sai[:5])

#sai=[1,2,3,4,5,6,6,7,7,8,9]
#print(sai[::-1])

#sai=[1,2,3,4,5,6,6,7,7,8,9]
#sai[0]="sai"
#print(sai)



#aparana=[1,2,3,45,6]
#variable.method()
#aparana.append(123)
#print(aparana)




#ram=[12,3]
#ram.extend([1,2,3])
#print(ram)


from ast import Continue


ram=[1,1,1,1,2,3]
#print(ram.count(1))
#ram.pop(1)
#ram.remove(1)
#print(ram)
#ram.reverse()
#print(ram)
#print(ram.index(1))

#print(len(ram))

#ram.insert(5,"ram")
#print(ram)


#descending order by the reverse=true method 
#c=[1,23,4,65,4,7,4,6,4]
#c.sort(reverse=True)
#print(c) 


#ascending order without using the reverse=true method
#c=[1,23,4,65,4,7,4,6,4]
#c.sort()
#print(c)


#list comprension 

#list=["even" if i%2==0 else "odd" for i in range(10)]
#print(list)

#s=[1,2,34,5,6]
#for i in range(len(s)):
  #if s[i]==3:
   #    print(i)


#s=[1,2,3,6,6,6,6,6,7,8,9]
#n=[]
#for i in s:
#    if i==6:
#        s.remove(6)
#   else:
#       n.append(i)
 #       print(n)


#a=['app','ora','nell','gudur']
#n=[]
#for x in ['app','ora','cheery']:
#    if 'a' in x:
#       n.append(x)
#       print(n)


#fruits=['app','ora','vija','jamu']
#n=[x for x in fruits if 'a' in x]
#print(n)


conversation=[]
while True:
    msg=input("enter message:")
    if msg=="critical":
        print("critical msg is executed...")
        break
    if msg == "" or msg=="spam":
       Continue
    if msg=="exit":
      break
    conversation.append(msg)
    print("  ")
    print("conversation ended")

    print("conversation")
    for i in conversation:
       print(i)
       print("  ")
print("print last 2 msg only")     
print(conversation[-2])
print(conversation[-1])
removed= conversation.pop()
print("conversation after removing last element:", removed)