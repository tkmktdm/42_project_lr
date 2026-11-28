# ft_itoa（function / malloc）

## 問題文

```
Assignment name  : ft_itoa
Expected files   : ft_itoa.c
Allowed functions: malloc
--------------------------------------------------------------------------------

Write a function that converts an int to a newly allocated string, and
returns it.

Your function must be declared as follows:

char	*ft_itoa(int nbr);
```

### 日本語訳

int を、malloc で確保した新しい文字列に変換して返す関数を書け。（INT_MIN も渡されると考えておく）

## 解答

`char *ft_itoa(int nbr);` — **INT_MIN（-2147483648）でも正しく動くこと**。

```c
#include <stdlib.h>

char	*ft_itoa(int nbr)
{
	long	n;
	int		len;
	char	*s;

	n = nbr;
	len = (n <= 0);
	while (n)
	{
		n /= 10;
		len++;
	}
	s = malloc(len + 1);
	if (!s)
		return (NULL);
	s[len] = '\0';
	n = nbr;
	if (n < 0)
	{
		s[0] = '-';
		n = -n;
	}
	if (n == 0)
		s[0] = '0';
	while (n)
	{
		s[--len] = n % 10 + '0';
		n /= 10;
	}
	return (s);
}
```

`long` に入れてから符号を反転するので、INT_MIN でもオーバーフローしない。
