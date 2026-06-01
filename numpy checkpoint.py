#create the grades array
import numpy  as np
grades = np.array([85,90,88,93,78,67,54,57])

mean= np .mean(grades)
median=np.median(grades)
std_dev= np.std(grades)

maximum=np.max(grades)
minimum=np.min(grades)
 
sorted_grades= np.sort(grades)

highest_index=np.argmax(grades)

count_above_90 = np.sum(grades >90)
#percentage of over 90
percent_above_90=np.mean (grades>90)*100
#percentage below 75
percent_below_75=np.mean(grades<75)*100
#high performers
high_performers= grades[grades>90]

passing_grades=grades[grades>75]

print(f"Grades:{grades}")
print(f"Mean:{mean}")
print(f"Median:{median}")
print(f"Standard_deviation:{std_dev}")
print(f"Maximum grades:{maximum}")
print(f"Minimum grades :{minimum}")
print(f"Sorted:{sorted_grades}")
print(f"Index of highest grade:{highest_index}")
print(f"Count above 90:{count_above_90}")
print(f" Percent below 75:{percent_below_75}")
print(f"High performers:{high_performers}")
print(f"Passing grades:{passing_grades}")

