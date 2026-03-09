import numpy as np

# list_1 = [1,2,3,4,5]
# print('List : ',list_1[0])
# print(type(list_1))

# my_array = np.array([1,2,3,4,5])

# print('ARRAY : ', my_array[0])
# print(type(my_array[3]))

#Task 1: Data Type Objects in NumPy
#=======1.Create a NumPy array using np.array() function and specify the data type as 'int32.' Print the array and its data type.
print("\n===Task1-1===\n")
array1=np.array([11,22,33],dtype='int32')
print('\narray is : ',array1)
print('\nData type is : ',array1.dtype)

#=======2.Create another NumPy array using np.array() with the data type as 'float64.' Print the array and its data type.
print("===\nTask1-2===\n")

array2=np.array([10,20,30], dtype='float64')
print('\narray is : ',array2)
print('\nData type is : ',array2.dtype)


#Task 2: One-Dimensional and Multidimensional Arrays
#1. Create a one-dimensional NumPy array containing the integers from 1 to 5. Print the array.
print("===\nTask2-1===\n")
arr1=np.array([1,2,3,4,5])
print('\n',arr1)

#2.Create a two-dimensional NumPy array (matrix) with the following values:
#Let's use these specific values to form a 3 X 3 grid:
#Row 1: 10, 20, 30
#Row 2: 40, 50, 60
#Row 3: 70, 80, 90
print("===\nTask2-2===\n")
arr2=np.array([[10,20,30],[40,50,60],[70,80,90]])
print("\n")
print(arr2)

# Task 3: NumPy Operations
#1.Create two NumPy arrays arr1 and arr2 with any values of your choice. Perform element-wise addition, subtraction, multiplication, and division between these arrays and print the results.
print("\n")
print("===\nTask3-1===\n")
ar1=np.array([1,2,3])
ar2=np.array([4,5,6])
print("\narr_addition : ",ar1+ar2)
print("\narr_subtraction : ",ar2-ar1)
print("\narr_multiplication : ",ar1*ar2)
print("\narr_division : ",ar2/ar1)


#2.Calculate the dot product between arr1 and arr2. Print the result.
print("===\nTask3-2===\n")
print('\nDot product of two arrays is : ', np.dot(ar1, ar2))


#3.Use NumPy to calculate the mean, median, and standard deviation of arr1. 
print("===\nTask3-3===\n")
print('\nMean is : ',np.mean(ar1))
print('\nMedian is : ',np.median(ar2))
print('\nSTD Deviation is : ',np.std(ar2))
