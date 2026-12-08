class Solution(object):
    def sumOfTheDigitsOfHarshadNumber(self, x):
        temp=x
        sum=0
        while temp>0:
            digit=temp%10
            sum=sum+digit
            temp=temp//10

        if x%sum==0:
            return sum
        else:
            return -1
        
        """
        :type x: int
        :rtype: int
        """
        