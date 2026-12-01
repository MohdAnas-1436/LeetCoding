import math

class Solution:
	def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
		ab = math.lcm(a, b)
		bc = math.lcm(b, c)
		ac = math.lcm(a, c)
		abc = math.lcm(a, b, c)

		def count_ugly(x: int) -> int:
			return (
				(x // a) + (x // b) + (x // c)
				- (x // ab) - (x // bc) - (x // ac)
				+ (x // abc)
			)

		low, high = 1, 2 * 10**9

		while low < high:
			mid = low + (high - low) // 2
			if count_ugly(mid) < n:
				low = mid + 1
			else:
				high = mid


		return low