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
	int	len;
	int	step;
	int	*tab;
	int	i;

	step = -1;
	len = end - start + 1;
	if (start > end)
	{
		step = 1;
		len = start - end + 1;
	}
	tab = malloc(sizeof(int) * len);
	if (!tab)
		return (NULL);
	i = 0;
	while (i < len)
	{
		tab[i] = end + i * step;
		i++;
	}
	return (tab);
}
```
