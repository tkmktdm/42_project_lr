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

int	ft_atoi(char *s)
{
	int	n;

	n = 0;
	while (*s >= '0' && *s <= '9')
		n = n * 10 + (*s++ - '0');
	return (n);
}

void	put_hex(int n)
{
	if (n >= 16)
		put_hex(n / 16);
	write(1, &"0123456789abcdef"[n % 16], 1);
}

int	main(int argc, char **argv)
{
	if (argc == 2)
		put_hex(ft_atoi(argv[1]));
	write(1, "\n", 1);
	return (0);
}
```
