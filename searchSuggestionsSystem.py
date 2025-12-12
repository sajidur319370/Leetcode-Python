from typing import List


class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        products.sort()
        res = []
        l = 0
        r = len(products) - 1
        for i in range(len(searchWord)):
            while l <= r and \
                    (len(products[l]) <= i or products[l][i] != searchWord[i]):
                l += 1
            while l <= r and \
                    (len(products[r]) <= i or products[r][i] != searchWord[i]):
                r -= 1
            valid_range = r - l + 1
            suggest = []
            for j in range(l, l + min(3, valid_range)):
                suggest.append(products[j])
            res.append(suggest)
        return res


# Time: O(M*logN+M)
# Space: O(M+logN)

sn = Solution()
print(sn.suggestedProducts(products=["mobile", "mouse", "moneypot", "monitor", "mousepad"], searchWord="mouse"))
print(sn.suggestedProducts(products=["havana"], searchWord="havana"))
