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
	int	len;
	int	step;
	int	*tab;
	int	i;

	step = 1;
	len = end - start + 1;
	if (start > end)
	{
		step = -1;
		len = start - end + 1;
	}
	tab = malloc(sizeof(int) * len);
	if (!tab)
		return (NULL);
	i = 0;
	while (i < len)
	{
		tab[i] = start + i * step;
		i++;
	}
	return (tab);
}
```
