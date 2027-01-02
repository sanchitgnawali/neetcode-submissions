class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.follows = defaultdict(set)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append([-self.time, tweetId])

    def getNewsFeed(self, userId: int) -> List[int]:
        # get the list of users to fetch posts
        users = [userId]
        
        if self.follows[userId]:
            users.extend(self.follows[userId])
        
        # fetch tweets from the hash map for each user
        posts = []
        for user in users:
                posts.extend(self.tweets[user])
        
        res = []
        heapq.heapify(posts)
        while posts and len(res) < 10:
            time, curr = heapq.heappop(posts)
            if not curr in res:
                res.append(curr)


        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if self.follows[followerId]:
            self.follows[followerId].discard(followeeId)
        
