class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        if not pairs:
            return pairs

        def quicksort(left: int, right: int) -> None:
            if left >= right:
                return

            pivot = pairs[right]

            pIndex = left
            for r in range(left, right):
                if pairs[r].key < pivot.key:
                    pairs[pIndex], pairs[r] = pairs[r], pairs[pIndex]
                    pIndex += 1

            # now we should have our values sorted according to pivot
            pairs[pIndex], pairs[right] = pairs[right], pairs[pIndex]

            # run quicksort on left of pivot
            quicksort(left, pIndex - 1)
            # run quicksort on right of pivot
            quicksort(pIndex + 1, right)

        quicksort(0, len(pairs) - 1)
        return pairs

