n=int(input("Enter a number: "))
nums=[]
for i in range(n):
    value=int(input("Enter a array numbers: "))
    nums.append(value)
position=0

for i in range(len(nums)):
    if nums[i]!=0:
        nums[position]=nums[i]
        position+=1

for i in range(position,len(nums)):
    nums[i]=0

print(nums)