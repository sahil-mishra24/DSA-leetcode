class Solution(object):
    def compress(self, chars):
        s = "".join(chars)
        count = 1
        result = ""

        for i in range(1, len(s)):
            if s[i] == s[i-1]:
                count += 1
            else:
                result += s[i-1]

                if count > 1:
                    result += str(count)

                count = 1

        if len(s) > 0:
            result += s[-1]

            if count > 1:
                result += str(count)

        chars[:] = list(result)
        return len(chars)
        """
        :type chars: List[str]
        :rtype: int
        """
        