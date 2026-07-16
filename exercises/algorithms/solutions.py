"""算法篇的完整、可独立运行解答。"""

from __future__ import annotations

from bisect import bisect_left
from collections import Counter, defaultdict, deque
from dataclasses import dataclass
from heapq import heappush, heapreplace
from random import Random


def two_sum(nums: list[int], target: int) -> tuple[int, int]:
    seen: dict[int, int] = {}
    for index, value in enumerate(nums):
        if target - value in seen:
            return seen[target - value], index
        seen[value] = index
    raise ValueError("no solution")


def group_anagrams(words: list[str]) -> list[list[str]]:
    groups: dict[tuple[int, ...], list[str]] = defaultdict(list)
    for word in words:
        counts = [0] * 26
        for char in word:
            counts[ord(char) - ord("a")] += 1
        groups[tuple(counts)].append(word)
    return list(groups.values())


def two_sum_sorted(nums: list[int], target: int) -> tuple[int, int]:
    left, right = 0, len(nums) - 1
    while left < right:
        current = nums[left] + nums[right]
        if current == target:
            return left, right
        if current < target:
            left += 1
        else:
            right -= 1
    raise ValueError("no solution")


def longest_unique_substring(text: str) -> int:
    last_seen: dict[str, int] = {}
    left = best = 0
    for right, char in enumerate(text):
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
        last_seen[char] = right
        best = max(best, right - left + 1)
    return best


def min_subarray_len(target: int, nums: list[int]) -> int:
    left = current_sum = 0
    best = len(nums) + 1
    for right, value in enumerate(nums):
        current_sum += value
        while current_sum >= target:
            best = min(best, right - left + 1)
            current_sum -= nums[left]
            left += 1
    return 0 if best == len(nums) + 1 else best


def is_valid_parentheses(text: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for char in text:
        if char in pairs.values():
            stack.append(char)
        elif char in pairs and (not stack or stack.pop() != pairs[char]):
            return False
    return not stack


def days_until_warmer(temperatures: list[int]) -> list[int]:
    answer = [0] * len(temperatures)
    stack: list[int] = []
    for index, temperature in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temperature:
            previous = stack.pop()
            answer[previous] = index - previous
        stack.append(index)
    return answer


@dataclass
class ListNode:
    value: int
    next: ListNode | None = None


def reverse_list(head: ListNode | None) -> ListNode | None:
    previous = None
    current = head
    while current is not None:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node
    return previous


def has_cycle(head: ListNode | None) -> bool:
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next if slow is not None else None
        fast = fast.next.next
        if slow is fast:
            return True
    return False


@dataclass
class TreeNode:
    value: int
    left: TreeNode | None = None
    right: TreeNode | None = None


def max_depth(root: TreeNode | None) -> int:
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


def level_order(root: TreeNode | None) -> list[list[int]]:
    if root is None:
        return []
    queue = deque([root])
    levels: list[list[int]] = []
    while queue:
        level: list[int] = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.value)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        levels.append(level)
    return levels


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    if k < 0 or k > len(set(nums)):
        raise ValueError("k must be between 0 and the number of unique values")
    heap: list[tuple[int, int]] = []
    for value, frequency in Counter(nums).items():
        item = (frequency, value)
        if len(heap) < k:
            heappush(heap, item)
        elif k and frequency > heap[0][0]:
            heapreplace(heap, item)
    return [value for _, value in heap]


def count_islands(grid: list[list[str]]) -> int:
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    islands = 0

    def flood_fill(start_row: int, start_col: int) -> None:
        stack = [(start_row, start_col)]
        grid[start_row][start_col] = "0"
        while stack:
            row, col = stack.pop()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = row + dr, col + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                    grid[nr][nc] = "0"
                    stack.append((nr, nc))

    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == "1":
                islands += 1
                flood_fill(row, col)
    return islands


def can_finish(num_courses: int, prerequisites: list[tuple[int, int]]) -> bool:
    graph = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses
    for course, prerequisite in prerequisites:
        graph[prerequisite].append(course)
        indegree[course] += 1
    queue = deque(i for i, degree in enumerate(indegree) if degree == 0)
    completed = 0
    while queue:
        prerequisite = queue.popleft()
        completed += 1
        for course in graph[prerequisite]:
            indegree[course] -= 1
            if indegree[course] == 0:
                queue.append(course)
    return completed == num_courses


def permutations(nums: list[int]) -> list[list[int]]:
    results: list[list[int]] = []
    path: list[int] = []
    used = [False] * len(nums)

    def backtrack() -> None:
        if len(path) == len(nums):
            results.append(path.copy())
            return
        for index, value in enumerate(nums):
            if used[index]:
                continue
            used[index] = True
            path.append(value)
            backtrack()
            path.pop()
            used[index] = False

    backtrack()
    return results


def min_coins(coins: list[int], amount: int) -> int:
    impossible = amount + 1
    dp = [0] + [impossible] * amount
    for current in range(1, amount + 1):
        for coin in coins:
            if coin <= current:
                dp[current] = min(dp[current], dp[current - coin] + 1)
    return -1 if dp[amount] == impossible else dp[amount]


def length_of_lis(nums: list[int]) -> int:
    tails: list[int] = []
    for value in nums:
        index = bisect_left(tails, value)
        if index == len(tails):
            tails.append(value)
        else:
            tails[index] = value
    return len(tails)


def brute_two_sum_exists(nums: list[int], target: int) -> bool:
    return any(
        nums[i] + nums[j] == target
        for i in range(len(nums))
        for j in range(i + 1, len(nums))
    )


def has_two_sum(nums: list[int], target: int) -> bool:
    seen: set[int] = set()
    for value in nums:
        if target - value in seen:
            return True
        seen.add(value)
    return False


def differential_test(seed: int = 0, cases: int = 1000) -> None:
    rng = Random(seed)
    for _ in range(cases):
        nums = [rng.randint(-5, 5) for _ in range(rng.randint(0, 8))]
        target = rng.randint(-10, 10)
        assert has_two_sum(nums, target) == brute_two_sum_exists(nums, target)


def self_check() -> None:
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum_sorted([1, 2, 4, 7], 9) == (1, 3)
    assert longest_unique_substring("abcabcbb") == 3
    assert min_subarray_len(7, [2, 3, 1, 2, 4, 3]) == 2
    assert is_valid_parentheses("{[]}")
    assert days_until_warmer([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert max_depth(TreeNode(1, TreeNode(2), TreeNode(3))) == 2
    assert count_islands([["1", "1", "0"], ["0", "1", "0"], ["1", "0", "1"]]) == 3
    assert can_finish(2, [(1, 0)])
    assert len(permutations([1, 2, 3])) == 6
    assert min_coins([1, 2, 5], 11) == 3
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    differential_test()


if __name__ == "__main__":
    self_check()
    print("all algorithm checks passed")
