import random
from collections import defaultdict
class RandomizedSet(object):
    
    def __init__(self):
       self.d = defaultdict(int)

    def insert(self, val):
        if val in self.d:
            return False
        else:
            self.d[val]+=1
            return True

    def remove(self, val):
        if val not in self.d:
            return False
        else:
            del self.d[val]
            return True

    def getRandom(self):
        n = len(self.d)
        j = random.randint(0, n-1)
        for i, val  in enumerate(self.d.keys()):
            if i == j:
                return val 
        


# Your RandomizedSet object will be instantiated and called as such:
# 
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()

# Init an empty set.
randomSet = RandomizedSet()
res = []
# Inserts 1 to the set. Returns true as 1 was inserted successfully.
res.append(randomSet.insert(1));

# Returns false as 2 does not exist in the set.
res.append(randomSet.remove(2));

# Inserts 2 to the set, returns true. Set now contains [1,2].
res.append(randomSet.insert(2));

# getRandom should return either 1 or 2 randomly.
res.append(randomSet.getRandom());

# Removes 1 from the set, returns true. Set now contains [2].
res.append(randomSet.remove(1));

# 2 was already in the set, so return false.
res.append(randomSet.insert(2));

# Since 2 is the only number in the set, getRandom always return 2.
res.append(randomSet.getRandom());


print(res)