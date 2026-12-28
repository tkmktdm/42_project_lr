# ft_range（function / malloc）

## 問題文

```
Assignment name  : ft_range
Expected files   : ft_range.c
Allowed functions: malloc
--------------------------------------------------------------------------------

Write a function that allocates and returns an array of int containing all
values from start to end, both included.

Examples:
- (1, 3) gives 1, 2, 3
- (-1, 2) gives -1, 0, 1, 2
- (0, -3) gives 0, -1, -2, -3

Your function must be declared as follows:

int	*ft_range(int start, int end);
```

### 日本語訳

start から end までのすべての値（両端を含む）を入れた int の配列を malloc して返す関数を書け。

例：
- (1, 3) → 1, 2, 3
- (-1, 2) → -1, 0, 1, 2
- (0, -3) → 0, -1, -2, -3

## 解答

`int *ft_range(int start, int end);` — start から end まで（両端を含む）の配列を返す。
例: (1, 3) → `1, 2, 3`、(0, -3) → `0, -1, -2, -3`

```c
#include <stdlib.h>

int	*ft_range(int start, int end)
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
		res[i] = start;
		if (start < end)
			start++;
		else
			start--;
		i++;
	}
	return (res);
}
```

## 解説

**考え方：** 個数を数える → その分だけ malloc → `start` を `end` に1ずつ近づけながら入れる。

`(0, -3)` のとき（個数は 0 − (−3) + 1 = 4）：

| i | 入れる値 | そのあとの start |
|---|---|---|
| 0 | 0 | -1 |
| 1 | -1 | -2 |
| 2 | -2 | -3 |
| 3 | -3 | 終わり |

**なんで？**

- **`+ 1` は？** 両端を含むから。1〜3 は 3 − 1 = 2 ではなく3個
- **`sizeof(int) * len` は？** malloc は個数ではなくバイト数を渡すため。int は1個4バイト
- **`start < end` で分けるのは？** 増やす場合と減らす場合の両方があるから
