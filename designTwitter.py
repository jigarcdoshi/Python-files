from collections import deque

class Twitter(object):

    def __init__(self):
        """
        Initialize your data structure here.
        """
        self.tweets = {}
        self.follows = {}
        self.followedby = {}

    def postTweet(self, userId, tweetId):
        def helper(uid, tid):
            if uid in self.tweets:
                tempdeq = self.tweets[uid]
                tempdeq.appendleft(tid)
                if len(tempdeq) > 10:
                    tempdeq.pop()
            else:
                d = deque()
                d.append(tid)
                self.tweets[uid] = d      

        if userId in self.followedby:
            for uid in self.followedby[userId]: 
                helper(uid, tweetId)
        helper(userId, tweetId)

    def getNewsFeed(self, userId):
        """
        Retrieve the 10 most recent tweet ids in the user's news feed. 
        Each item in the news feed must be posted by users who the user followed or by the user herself.
        Tweets must be ordered from most recent to least recent.
        :type userId: int
        :rtype: List[int]
        """
        arr = []
        for i in self.tweets[userId]:
            arr.append(i)
        return arr

    def follow(self, followerId, followeeId):
        """
        Follower follows a followee. If the operation is invalid, it should be a no-op.
        :type followerId: int
        :type followeeId: int
        :rtype: None
        """
        if followerId in self.follows:
            self.follows[followerId].append(followeeId)
        else:
            self.follows[followerId] = [followeeId]
        
        if followeeId in self.followedby:
            self.followedby[followeeId].append(followerId)
        else:
            self.followedby[followeeId] = [followerId]


    def unfollow(self, followerId, followeeId):
        """
        Follower unfollows a followee. If the operation is invalid, it should be a no-op.
        :type followerId: int
        :type followeeId: int
        :rtype: None
        """
        feetweets = self.tweets[followeeId]
        fltweets = self.tweets[followerId]
        for i in feetweets:
            if i in fltweets:
                fltweets.remove(i)
        self.tweets[followerId] = fltweets

        arr = self.follows[followerId]
        for i, val in enumerate(arr):
            if val == followeeId:
                del arr[i]

        arr = self.followedby[followeeId]
        for i, val in enumerate(arr):
            if val == followerId:
                del arr[i]



["Twitter","postTweet","getNewsFeed","follow","getNewsFeed","unfollow","getNewsFeed"]
[[],[1,1],[1],[2,1],[2],[2,1],[2]]

obj = Twitter()
obj.postTweet(1,5)
print(obj.getNewsFeed(1))

#  User 1 follows user 2.
obj.follow(1, 2)

#  User 2 posts a new tweet (id = 6).
obj.postTweet(2, 6)
print(obj.getNewsFeed(2))
# // User 1's news feed should return a list with 2 tweet ids -> [6, 5].
# // Tweet id 6 should precede tweet id 5 because it is posted after tweet id 5.
print(obj.getNewsFeed(1))

# // User 1 unfollows user 2.
obj.unfollow(1, 2)

# // User 1's news feed should return a list with 1 tweet id -> [5],
# // since user 1 is no longer following user 2.
print(obj.getNewsFeed(1))