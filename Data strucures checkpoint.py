#multiplies items in a list
numbers=[5,9,9,7]
result=1
for num in numbers:
    result*=num
print(result)

#arranging tuples in an ascending order
coordinates=[(2,4),(3,7),(3,2),(6,8),(5,5),(6,3)]
sorted_coordinates=sorted(coordinates,key=lambda x:x[1])
print(sorted_coordinates)


#adding values for common keys in dictionary
dict1={"a":344,"b":677,"c":700,"d":509}
dict2={"c":453, "b":900, "d":278,"a":678}

result={}
for key in dict1:
    result[key]=dict1[key]+dict2[key]
print(result)

mean_scores=[("maths",56.45),("English",67.29),("Science",47.64),("Swahili",69.34)]
sorted_mean_scores=sorted(mean_scores,key =lambda x:x[1])
print(sorted_mean_scores)


students={"Olivia","Matt","Kelly","Jules","Clara"}
students.add("Maria")
students.remove("Matt")
for students in students:
    print(students)

