class MedianFinder:
    def balance(self, left, right):
        while len(self.left)-len(self.right) not in range(-1,2):
            if len(left) > len(right):
                l = -heapq.heappop(left)
                heapq.heappush(right, l)
            else:
                r = heapq.heappop(right)
                heapq.heappush(left, -r)


    def transfer(self, left, right):
        while(-left[0] > right[0]):
            l = -heapq.heappop(left)
            heapq.heappush(right, l)

    def __init__(self):
        self.left = []
        self.right = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.left, -num)

        # check if left <= right
        if self.left and self.right and -self.left[0] > self.right[0]:
            self.transfer(self.left, self.right)
        
        # balance
        if len(self.left)-len(self.right) not in range(-1,2):
            self.balance(self.left, self.right)

        

    def findMedian(self) -> float:
        if len(self.left) == len(self.right):
            return (-self.left[0]+self.right[0]) / 2
        elif len(self.left) > len(self.right):
            return -self.left[0]
        else:
            return self.right[0]
        