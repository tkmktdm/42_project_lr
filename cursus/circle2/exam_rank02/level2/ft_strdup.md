# ft_strdup（function / malloc）

## 問題文

```
Assignment name  : ft_strdup
Expected files   : ft_strdup.c
Allowed functions: malloc
--------------------------------------------------------------------------------

Reproduce the behavior of the function strdup (man strdup).

Your function must be declared as follows:

char	*ft_strdup(char *src);
```

### 日本語訳

関数 strdup と同じ動きを再現せよ（man strdup）。
src のコピーを malloc で作って返す。

## 解答

`char *ft_strdup(char *src);`

```c
#include <stdlib.h>

char	*ft_strdup(char *src)
{
	char	*dst;
	int		len;
	int		i;

	len = 0;
	while (src[len])
		len++;
	dst = malloc(len + 1);
	if (!dst)
		return (NULL);
	i = 0;
	while (i <= len)
	{
		dst[i] = src[i];
		i++;
	}
	return (dst);
}
```
