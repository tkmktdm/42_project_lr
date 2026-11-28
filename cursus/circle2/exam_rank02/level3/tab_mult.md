# tab_mult（program / write）

## 問題文

```
Assignment name  : tab_mult
Expected files   : tab_mult.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a number and displays its multiplication table from
1 to 9, in the format shown in the examples.

The number is always strictly positive and fits in an int, and so does the
number multiplied by 9.

If there are no arguments, display only a newline.

Examples:

$> ./tab_mult "9" | cat -e
1 x 9 = 9$
2 x 9 = 18$
3 x 9 = 27$
4 x 9 = 36$
5 x 9 = 45$
6 x 9 = 54$
7 x 9 = 63$
8 x 9 = 72$
9 x 9 = 81$
$> ./tab_mult | cat -e
$
$>
```

### 日本語訳

数を1つ受け取り、その数の掛け算の表（1〜9）を、例と同じ形式で表示するプログラムを書け。

その数は常に1以上で int に収まり、9倍しても int に収まる。

引数がなければ、改行だけを表示する。

## 解答

`./tab_mult 9` →

```
1 x 9 = 9
2 x 9 = 18
...
9 x 9 = 81
```

```c
#include <unistd.h>

int	ft_atoi(char *s)
{
	int	n;

	n = 0;
	while (*s >= '0' && *s <= '9')
		n = n * 10 + (*s++ - '0');
	return (n);
}

void	put_nbr(int n)
{
	char	c;

	if (n >= 10)
		put_nbr(n / 10);
	c = n % 10 + '0';
	write(1, &c, 1);
}

int	main(int argc, char **argv)
{
	int	n;
	int	i;

	if (argc != 2)
	{
		write(1, "\n", 1);
		return (0);
	}
	n = ft_atoi(argv[1]);
	i = 1;
	while (i <= 9)
	{
		put_nbr(i);
		write(1, " x ", 3);
		put_nbr(n);
		write(1, " = ", 3);
		put_nbr(i * n);
		write(1, "\n", 1);
		i++;
	}
	return (0);
}
```
