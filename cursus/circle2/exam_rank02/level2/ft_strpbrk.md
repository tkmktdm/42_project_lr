# ft_strpbrk（function）

> ⚠ 練習ツール（42_examshell）の問題セットには入っていない問題。ft_strcspn と同じ形なので、余裕があれば。

## 問題文

```
Assignment name  : ft_strpbrk
Expected files   : ft_strpbrk.c
Allowed functions: None
--------------------------------------------------------------------------------

Reproduce exactly the behavior of the function strpbrk (man strpbrk).

Your function must be declared as follows:

char	*ft_strpbrk(const char *s1, const char *s2);
```

### 日本語訳

関数 strpbrk と同じ動きを正確に再現せよ（man strpbrk）。
s1 の中で、s2 に含まれるどれかの文字が最初に出てくる場所を返す。なければ NULL。

## 解答

`char *ft_strpbrk(const char *s1, const char *s2);` — s1 の中で s2 のどれかの文字が最初に出てくる位置。なければ NULL。

```c
#include <stddef.h>

char	*ft_strpbrk(const char *s1, const char *s2)
{
	int	i;
	int	j;

	i = 0;
	while (s1[i])
	{
		j = 0;
		while (s2[j])
		{
			if (s1[i] == s2[j])
				return ((char *)&s1[i]);
			j++;
		}
		i++;
	}
	return (NULL);
}
```
