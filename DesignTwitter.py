import heapq
from collections import defaultdict
from typing import List


class Twitter:

    def __init__(self):
        self.count = 0
        self.user_tweet = defaultdict(list)
        self.follower_followee = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.user_tweet[userId].append([self.count, tweetId])
        self.count -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        result = []
        minHeap = []
        self.follower_followee[userId].add(userId)
        for followeeId in self.follower_followee[userId]:
            if followeeId in self.user_tweet:
                index = len(self.user_tweet[followeeId]) - 1
                count, tweetId = self.user_tweet[followeeId][index]
                minHeap.append([count, tweetId, followeeId, index - 1])
        heapq.heapify(minHeap)
        while minHeap and len(result) < 10:
            count, tweetId, followeeId, index = heapq.heappop(minHeap)
            result.append(tweetId)
            if index >= 0:
                count, tweetId = self.user_tweet[followeeId][index]
                heapq.heappush(minHeap, [count, tweetId, followeeId, index - 1])
        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follower_followee[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.follower_followee[followerId]:
            self.follower_followee[followerId].remove(followeeId)


# Time: O(K log K)
# Space: O(K)

# Your Twitter object will be instantiated and called as such:
obj = Twitter()
obj.postTweet(1, 5)
print(obj.getNewsFeed(1))
obj.follow(1, 2)
obj.postTweet(2, 6)
print(obj.getNewsFeed(1))
obj.unfollow(1, 2)
print(obj.getNewsFeed(1))
