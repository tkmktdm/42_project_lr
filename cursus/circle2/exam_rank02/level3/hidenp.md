# hidenp（program / write）

## 問題文

```
Assignment name  : hidenp
Expected files   : hidenp.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes two strings and displays 1 if the first string is
hidden in the second one, or 0 otherwise, followed by a newline.

The first string is hidden if all its characters can be found in the second
string, in the same order. The empty string is hidden in any string.

If the number of arguments is not 2, display only a newline.

Examples:

$> ./hidenp "abc" "xaybzc" | cat -e
1$
$> ./hidenp "abc" "cba" | cat -e
0$
$> ./hidenp "" "hello" | cat -e
1$
$> ./hidenp | cat -e
$
$>
```

### 日本語訳

2つの文字列を受け取り、1つ目の文字列が2つ目の中に隠れていれば 1、そうでなければ 0 を表示し、最後に改行を出すプログラムを書け。

1つ目の文字列のすべての文字が、2つ目の中に同じ順番で見つかれば「隠れている」。空文字列はどんな文字列にも隠れている。

引数が2個でなければ、改行だけを表示する。

## 解答

`./hidenp s1 s2` — s1 が s2 の中に順番通り隠れていれば `1`、なければ `0`（wdmatch と同じ判定）。空の s1 は `1`。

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
		if (argv[1][i])
			write(1, "0", 1);
		else
			write(1, "1", 1);
	}
	write(1, "\n", 1);
	return (0);
}
```
