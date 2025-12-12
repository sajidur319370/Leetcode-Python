class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        if s1 == s2:
            return True
        else:
            cnt = 0
            swap_idx = []
            for i in range(len(s1)):
                if s1[i] != s2[i]:
                    cnt += 1
                    swap_idx.append(i)
                if cnt > 2:
                    return False
            if cnt == 2:
                if s1[swap_idx[0]] == s2[swap_idx[1]] \
                        and s1[swap_idx[1]] == s2[swap_idx[0]]:
                    return True
        return False


sn = Solution()
print(sn.areAlmostEqual(s1="kelb", s2="kelb"))
print(sn.areAlmostEqual(s1="bank", s2="kanb"))
print(sn.areAlmostEqual(s1="banker", s2="kanber"))
print(sn.areAlmostEqual(s1="bank", s2="kank"))
print(sn.areAlmostEqual(s1="banker", s2="kanbed"))
