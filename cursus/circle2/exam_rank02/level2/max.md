# max（function）

## 問題文

```
Assignment name  : max
Expected files   : max.c
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that takes an array of int and its length, and returns the
largest value in the array.

If the length is 0, return 0.

Your function must be declared as follows:

int	max(int *tab, unsigned int len);
```

### 日本語訳

int の配列とその長さを受け取り、配列の中の最大値を返す関数を書け。

長さが 0 なら 0 を返す。

## 解答

`int max(int *tab, unsigned int len);` — 最大値を返す。len が 0 なら 0。

```c
int	max(int *tab, unsigned int len)
{
	unsigned int	i;
	int				m;

	if (len == 0)
		return (0);
	m = tab[0];
	i = 1;
	while (i < len)
	{
		if (tab[i] > m)
			m = tab[i];
		i++;
	}
	return (m);
}
```
