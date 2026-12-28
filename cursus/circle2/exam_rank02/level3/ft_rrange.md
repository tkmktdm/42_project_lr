# ft_rrange（function / malloc）

## 問題文

```
Assignment name  : ft_rrange
Expected files   : ft_rrange.c
Allowed functions: malloc
--------------------------------------------------------------------------------

Write a function that allocates and returns an array of int containing all
values from end to start, both included.

Examples:
- (1, 3) gives 3, 2, 1
- (-1, 2) gives 2, 1, 0, -1
- (0, -3) gives -3, -2, -1, 0

Your function must be declared as follows:

int	*ft_rrange(int start, int end);
```

### 日本語訳

end から start までのすべての値（両端を含む）を入れた int の配列を malloc して返す関数を書け。

例：
- (1, 3) → 3, 2, 1
- (-1, 2) → 2, 1, 0, -1
- (0, -3) → -3, -2, -1, 0

## 解答

`int *ft_rrange(int start, int end);` — **end から start へ**の配列。
例: (1, 3) → `3, 2, 1`、(0, -3) → `-3, -2, -1, 0`

```c
#include <stdlib.h>

int	*ft_rrange(int start, int end)
{
	int i = 0;
	int len = end - start + 1;
	int *res;

	if (start > end)
		len = start - end + 1;
	res = malloc(sizeof(int) * len);
	if (!res)
		return (NULL);
	while (i < len)
	{
		res[i] = end;
		if (end < start)
			end++;
		else
			end--;
		i++;
	}
	return (res);
}
```

## 解説

**考え方：** ft_range の逆。`end` から始めて `start` に近づける。個数の数え方と malloc は同じ。

`(1, 3)` のとき：

| i | 入れる値 | そのあとの end |
|---|---|---|
| 0 | 3 | 2 |
| 1 | 2 | 1 |
| 2 | 1 | 終わり |

**ft_range と違う所：** while の中の `start` と `end` を入れ替えただけ。
