class UnionFind:

    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.rank = [1] * n

    def find(self, x):
        p = self.parent[x]

        while p != self.parent[p]:
            self.parent[p] = self.parent[self.parent[p]]
            p = self.parent[p]
        
        return p
    
    def union(self, x, y):
        p1, p2 = self.find(x), self.find(y)

        #compare the ranks of the parents

        if self.rank[p1] > self.rank[p2]:
            self.parent[p2] = p1
        elif self.rank[p1] < self.rank[p2]:
            self.parent[p1] = p2
        else:
            self.parent[p2] = p1
            self.rank[p1] += 1
    


class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        emailToAccount = {}
        uf = UnionFind(len(accounts))

        for i, a in enumerate(accounts):
            emails = a[1:]

            for e in emails:
                #map the email to the index(represents the account)

                #if the email is in the map already union the two accounts
                if e in emailToAccount:
                    uf.union(i, emailToAccount[e])
                else:
                    emailToAccount[e] = i
        
        #now we should have all disjoint sets created for the accounts as well as a mapping of every email to the account that they are mapped two.

        #some emails are mapped to multiple accounts so lets iterate through this emailToAccount mapping and actually merge all emails to the parent of the disjoint set its a part of
        accountToEmails = defaultdict(list)
        for email, acc in emailToAccount.items():
            parent = uf.find(acc)
            accountToEmails[parent].append(email)
        
        #now accountToEmails has a map of the parent index to a list of emails that belong to it.
        #last step is to construct the result using these values

        res = []

        for index, emailList in accountToEmails.items():
            accountName = accounts[index][0]
            emailList.sort()
            res.append([accountName] + emailList) 
        return res

