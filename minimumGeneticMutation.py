from collections import deque
from typing import List


class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: List[str]) -> int:
        gene_bank = set(bank)
        if endGene not in gene_bank:
            return -1
        visited = {startGene}
        q = deque([(startGene, 0)])
        while q:
            gene, mutation_num = q.popleft()
            if gene == endGene:
                return mutation_num
            for i in range(8):  # As gene length fixed 8
                for char in "AGCT":
                    new_gene = gene[:i] + char + gene[i + 1:]
                    if new_gene not in visited and new_gene in gene_bank:
                        q.append((new_gene, mutation_num + 1))
                        visited.add(new_gene)
        return -1


# Time Complexity=O(N)
# Space Complexity=O(N)


sn = Solution()
print(sn.minMutation(startGene="AACCGGTT", endGene="AACCGGTA", bank=["AACCGGTA"]))
print(sn.minMutation(startGene="AACCGGTT", endGene="AAACGGTA", bank=["AACCGGTA", "AACCGCTA", "AAACGGTA"]))
