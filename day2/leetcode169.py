nums=[3,2,3]
count=0
candidate=0
for num in nums:
    if count==0:
        candidate=num
    if num==candidate:
       count+=1
    else:
        count-=1
print("Output",candidate)


class Solution:
    def majorityElement(self, nums):
        count = 0
        candidate = None

        for num in nums:
            if count == 0:
                candidate = num

            if num == candidate:
                count += 1
            else:
                count -= 1

        return candidate