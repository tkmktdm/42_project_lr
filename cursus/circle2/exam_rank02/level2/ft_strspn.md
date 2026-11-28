# ft_strspn（function）

> ⚠ 練習ツール（42_examshell）の問題セットには入っていない問題。ft_strcspn と同じ形なので、余裕があれば。

## 問題文

```
Assignment name  : ft_strspn
Expected files   : ft_strspn.c
Allowed functions: None
--------------------------------------------------------------------------------

Reproduce exactly the behavior of the function strspn (man strspn).

Your function must be declared as follows:

size_t	ft_strspn(const char *s, const char *accept);
```

### 日本語訳

関数 strspn と同じ動きを正確に再現せよ（man strspn）。
s の先頭から、accept に含まれる文字だけが続く長さを返す。

## 解答

`size_t ft_strspn(const char *s, const char *accept);` — 先頭から accept の文字だけが続く長さ。

```c
#include <stddef.h>

size_t	ft_strspn(const char *s, const char *accept)
{
	size_t	i;
	size_t	j;

	i = 0;
	while (s[i])
	{
		j = 0;
		while (accept[j] && accept[j] != s[i])
			j++;
		if (!accept[j])
			return (i);
		i++;
	}
	return (i);
}
```
