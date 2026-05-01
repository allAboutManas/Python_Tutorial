# Example 1
sq= [ i*i for i in range(6) if i%3!=0]

print(sq)
# Example 2
nums = [-1,-3,7,8,4,5,9]

nums=[0 if val<0 else val for val in nums ]

print(nums)
# Example 3
words =["manas", "abc", "aman", "ayanokoji"]

words=[val.upper() for val in words]
print(words)