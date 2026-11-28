# ft_strcspn（function）

## 問題文

```
Assignment name  : ft_strcspn
Expected files   : ft_strcspn.c
Allowed functions: None
--------------------------------------------------------------------------------

Reproduce exactly the behavior of the function strcspn (man strcspn).

Your function must be declared as follows:

size_t	ft_strcspn(const char *s, const char *reject);
```

### 日本語訳

関数 strcspn と同じ動きを正確に再現せよ（man strcspn）。
s の先頭から、reject に含まれる文字が初めて出てくるまでの長さを返す。

## 解答

`size_t ft_strcspn(const char *s, const char *reject);` — 先頭から、reject の文字が初めて出てくるまでの長さ。

```c
#include <stddef.h>

size_t	ft_strcspn(const char *s, const char *reject)
{
	size_t	i;
	size_t	j;

	i = 0;
	while (s[i])
	{
		j = 0;
		while (reject[j])
		{
			if (s[i] == reject[j])
				return (i);
			j++;
		}
		i++;
	}
	return (i);
}
```
