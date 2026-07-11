from collections import defaultdict


class UnionFind:
    def __init__(self, n: int):
        self.parent = [i for i in range(n)]
        self.rank = [1] * n

    def find(self, v1: int) -> int:
        """ Finds the root parent for v1 """
        p1 = self.parent[v1]
        while p1 != self.parent[p1]:
            self.parent[p1] = self.parent[self.parent[p1]]
            p1 = self.parent[p1]
        return p1
    
    def union(self, v1: int, v2: int) -> bool:
        """
        Merges two disjoint sets.
        Returns:
            False if already merged
            True if not merged before
        """
        p1, p2 = self.find(v1), self.find(v2)
        if p1 == p2:
            # Already merged
            return False
        
        if self.rank[p1] < self.rank[p2]:
            # p2 is the bigger set, make p1 a child of p2
            self.parent[p1] = p2
            self.rank[p2] += self.rank[p1]
        else:
            self.parent[p2] = p1
            self.rank[p1] += self.rank[p2]

        return True


class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        uf = UnionFind(len(accounts))

        # create disjoint sets for all emails mapping them to accounts
        email_to_acc = {} # email -> index of account
        for i, account in enumerate(accounts):
            for email in account[1:]:
                if email in email_to_acc:
                    uf.union(i, email_to_acc[email])
                else:
                    email_to_acc[email] = i
        
        # create an email group containing list of emails for an account
        email_group = defaultdict(list) # index of acc -> list of emails
        for email, account_idx in email_to_acc.items():
            leader = uf.find(account_idx)
            email_group[leader].append(email)

        # merge accounts with the final email
        res = []
        for i, emails in email_group.items():
            name = accounts[i][0]
            res.append([name] + sorted(emails))

        return res






