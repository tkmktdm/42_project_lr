# sort_int_tab（function）

## 問題文

```
Assignment name  : sort_int_tab
Expected files   : sort_int_tab.c
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that sorts an array of int of the given size in ascending
order, in place. Duplicate values are kept.

Your function must be declared as follows:

void	sort_int_tab(int *tab, unsigned int size);
```

### 日本語訳

指定された大きさの int の配列を、その場で小さい順に並べる関数を書け。同じ値は残す。

## 解答

`void sort_int_tab(int *tab, unsigned int size);` — 昇順に並べる（同じ値があってもよい）。

```c
void	sort_int_tab(int *tab, unsigned int size)
{
	unsigned int	i;
	unsigned int	j;
	int				tmp;

	i = 0;
	while (i < size)
	{
		j = i + 1;
		while (j < size)
		{
			if (tab[j] < tab[i])
			{
				tmp = tab[i];
				tab[i] = tab[j];
				tab[j] = tmp;
			}
			j++;
		}
		i++;
	}
}
```

`size` は unsigned なので `size - 1` を使わない書き方にする（size が 0 だと巨大な数になる）。
