# rev_print（program / write）

## 問題文

```
Assignment name  : rev_print
Expected files   : rev_print.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays it in reverse order, followed
by a newline.

If the number of arguments is not 1, display only a newline.

Examples:

$> ./rev_print "zaz" | cat -e
zaz$
$> ./rev_print "abc def" | cat -e
fed cba$
$> ./rev_print | cat -e
$
$>
```

### 日本語訳

文字列を受け取り、逆順に表示し、最後に改行を出すプログラムを書け。

引数が1個でなければ、改行だけを表示する。

## 解答

文字列を逆順に出力する。

```c
#include <unistd.h>

int	main(int argc, char **argv)
{
	int	i;

	if (argc == 2)
	{
		i = 0;
		while (argv[1][i])
			i++;
		while (--i >= 0)
			write(1, &argv[1][i], 1);
	}
	write(1, "\n", 1);
	return (0);
}
```
