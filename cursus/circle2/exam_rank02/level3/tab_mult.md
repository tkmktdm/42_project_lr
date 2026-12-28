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

void	put_nbr(int n)
{
	char c;

	if (n >= 10)
		put_nbr(n / 10);
	c = n % 10 + '0';
	write(1, &c, 1);
}

int	ft_atoi(const char *str)
{
	int i = 0;
	int sign = 1;
	int res = 0;

	while (str[i] == ' ' || (str[i] >= 9 && str[i] <= 13))
		i++;
	if (str[i] == '-' || str[i] == '+')
	{
		if (str[i] == '-')
			sign = -1;
		i++;
	}
	while (str[i] >= '0' && str[i] <= '9')
	{
		res = res * 10 + (str[i] - '0');
		i++;
	}
	return (res * sign);
}

void	solve(char *s)
{
	int n = ft_atoi(s);
	int i = 1;

	while (i <= 9)
	{
		put_nbr(i);
		write(1, " x ", 3);
		put_nbr(n);
		write(1, " = ", 3);
		put_nbr(i * n);
		if (i < 9)
			write(1, "\n", 1);
		i++;
	}
}

int	main(int ac, char **av)
{
	if (ac == 2)
		solve(av[1]);
	write(1, "\n", 1);
	return (0);
}
```

## 解説

**考え方：** 1 から 9 まで繰り返し、1行を5つに分けて出す。

`9` の1行目：

| 順 | コード | 出るもの |
|---|---|---|
| 1 | `put_nbr(i)` | `1` |
| 2 | `write(1, " x ", 3)` | ` x ` |
| 3 | `put_nbr(n)` | `9` |
| 4 | `write(1, " = ", 3)` | ` = ` |
| 5 | `put_nbr(i * n)` | `9` |

**なんで？**

- **ft_atoi を使うのは？** 引数は文字列 `"9"` なので、数字に直さないと掛け算できない
- **`if (i < 9)` で改行を出すのは？** 最後の改行は main が出すから。毎回出すと、最後に改行が2つになる
