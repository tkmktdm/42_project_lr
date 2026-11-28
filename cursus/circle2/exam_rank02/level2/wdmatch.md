# wdmatch（program / write）

## 問題文

```
Assignment name  : wdmatch
Expected files   : wdmatch.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes two strings and checks whether the characters of
the first string can be found in the second string, in the same order (not
necessarily next to each other).

If so, display the first string followed by a newline. Otherwise, display
only a newline.

If the number of arguments is not 2, display only a newline.

Examples:

$> ./wdmatch "abc" "xaybzc" | cat -e
abc$
$> ./wdmatch "abc" "cba" | cat -e
$
$> ./wdmatch | cat -e
$
$>
```

### 日本語訳

2つの文字列を受け取り、1つ目の文字列の文字が、2つ目の文字列の中に同じ順番で見つかるか（隣り合っていなくてよい）を調べるプログラムを書け。

見つかれば1つ目の文字列を表示して改行を出す。見つからなければ改行だけを表示する。

引数が2個でなければ、改行だけを表示する。

## 解答

`./wdmatch s1 s2` — s1 の文字が順番通りに s2 の中に見つかれば（飛び飛びでよい）s1 を出力する。

```c
#include <unistd.h>

int	main(int argc, char **argv)
{
	int	i;
	int	j;

	if (argc == 3)
	{
		i = 0;
		j = 0;
		while (argv[1][i] && argv[2][j])
		{
			if (argv[1][i] == argv[2][j])
				i++;
			j++;
		}
		if (!argv[1][i])
		{
			i = 0;
			while (argv[1][i])
				write(1, &argv[1][i++], 1);
		}
	}
	write(1, "\n", 1);
	return (0);
}
```
