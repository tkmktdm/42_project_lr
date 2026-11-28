# ft_putstr（function）

## 問題文

```
Assignment name  : ft_putstr
Expected files   : ft_putstr.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a function that displays a string on the standard output.

Your function must be declared as follows:

void	ft_putstr(char *str);
```

### 日本語訳

文字列を標準出力に表示する関数を書け。

## 解答

`void ft_putstr(char *str);`

```c
#include <unistd.h>

void	ft_putstr(char *str)
{
	while (*str)
		write(1, str++, 1);
}
```
