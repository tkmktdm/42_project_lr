# print_hex（program / write）

## 問題文

```
Assignment name  : print_hex
Expected files   : print_hex.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a non-negative number written in base 10, and
displays it in base 16 using lowercase letters, followed by a newline.

If the number of arguments is not 1, display only a newline.

Examples:

$> ./print_hex "10" | cat -e
a$
$> ./print_hex "255" | cat -e
ff$
$> ./print_hex "0" | cat -e
0$
$> ./print_hex | cat -e
$
$>
```

### 日本語訳

10進数で書かれた0以上の数を受け取り、16進数（小文字）で表示し、最後に改行を出すプログラムを書け。

引数が1個でなければ、改行だけを表示する。

## 解答

正の整数（10進の文字列）を小文字の16進で出力する。

```c
#include <unistd.h>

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

void	put_hex(int n)
{
	char *hex = "0123456789abcdef";

	if (n >= 16)
		put_hex(n / 16);
	write(1, &hex[n % 16], 1);
}

void	solve(char *s)
{
	put_hex(ft_atoi(s));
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

**考え方：** put_nbr の 10 を 16 に変えただけ。10〜15 は `a`〜`f` にしたいので、文字の表から取る。

`26` のとき：

| 呼び出し | すること | 出す文字 |
|---|---|---|
| `put_hex(26)` | 26 ÷ 16 = 1 を先に呼ぶ | 最後に `hex[10]` = `a` |
| `put_hex(1)` | 16 より小さいので呼ばない | 最初に `hex[1]` = `1` |

出力は `1a`。

**なんで？**

- **`hex[n % 16]` は？** `"0123456789abcdef"` の n % 16 番目の文字。10番目が `a`
- **`&` を付けるのは？** write は文字そのものではなく、文字の場所を受け取るから
