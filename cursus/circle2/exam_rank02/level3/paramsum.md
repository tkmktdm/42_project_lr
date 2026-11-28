# paramsum（program / write）

## 問題文

```
Assignment name  : paramsum
Expected files   : paramsum.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that displays the number of arguments passed to it, followed
by a newline.

If there are no arguments, display 0 followed by a newline.

Examples:

$> ./paramsum "1" "2" "3" | cat -e
3$
$> ./paramsum "a" | cat -e
1$
$> ./paramsum | cat -e
0$
$>
```

### 日本語訳

渡された引数の数を表示し、最後に改行を出すプログラムを書け。

引数がなければ 0 と改行を表示する。

## 解答

渡された引数の数を出力する（引数なしなら `0`）。

```c
#include <unistd.h>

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
	(void)argv;
	put_nbr(argc - 1);
	write(1, "\n", 1);
	return (0);
}
```
