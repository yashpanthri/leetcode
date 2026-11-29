class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # pro = 1
        # prod_pre = [1]*len(nums)
        # prod_post = [1]*len(nums)
        # for i in range(len(nums)):
        #     prod_pre[i] = nums[i] * pro
        #     pro = prod_pre[i]
        # pro = 1
        # for i in range(len(nums)-1, -1, -1):
        #     prod_post[i] =  pro * nums[i]
        #     pro = prod_post[i]





        # answer=[]
        # for i in range(len(nums)):
        #     if i == 0:
        #         answer.append(prod_post[i+1])
        #     elif i == len(nums)-1:
        #         answer.append(prod_pre[i-1])
        #     else:
        #         answer.append(prod_post[i+1]*prod_pre[i-1])
        
        # return answer


        answer =[]
        l_mult, r_mult = 1,1
        l_arr = [1] * len(nums)
        r_arr = [1] * len(nums)
        for i in range (len(nums)):
            j = len(nums) - i -1
            l_arr[i] = l_mult
            r_arr[j] = r_mult
            l_mult *= nums[i]
            r_mult *=nums[j]
        for i in range(len(nums)):
            answer.append(l_arr[i] * r_arr[i])
        return answer