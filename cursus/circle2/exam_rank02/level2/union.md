# union（program / write）

## 問題文

```
Assignment name  : union
Expected files   : union.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes two strings and displays, without duplicates, the
characters that appear in either string, in the order they appear on the
command line, followed by a newline.

If the number of arguments is not 2, display only a newline.

Examples:

$> ./union "hello" "world" | cat -e
helowrd$
$> ./union "abc" "cde" | cat -e
abcde$
$> ./union | cat -e
$
$>
```

### 日本語訳

2つの文字列を受け取り、どちらかに出てくる文字を、コマンドラインに出てくる順番（1つ目→2つ目）で、重複なしに表示し、最後に改行を出すプログラムを書け。

引数が2個でなければ、改行だけを表示する。

## 解答

`./union s1 s2` — s1、s2 の順に、まだ出していない文字を出力する。

```c
#include <unistd.h>

int	main(int argc, char **argv)
{
	int				done[256] = {0};
	unsigned char	*s;
	int				k;

	if (argc == 3)
	{
		k = 1;
		while (k <= 2)
		{
			s = (unsigned char *)argv[k];
			while (*s)
			{
				if (!done[*s])
				{
					write(1, s, 1);
					done[*s] = 1;
				}
				s++;
			}
			k++;
		}
	}
	write(1, "\n", 1);
	return (0);
}
```
