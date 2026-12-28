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

void	solve(char *s1, char *s2)
{
	int i = 0;
	int j = 0;

	while (s1[i] && s2[j])
	{
		if (s1[i] == s2[j])
			i++;
		j++;
	}
	if (s1[i] == '\0')
		write(1, "1", 1);
	else
		write(1, "0", 1);
}

int	main(int ac, char **av)
{
	if (ac == 3)
		solve(av[1], av[2]);
	write(1, "\n", 1);
	return (0);
}
```

## 解説

**考え方：** s2 を1文字ずつ見ていく。s1 の「今探している文字」が見つかったときだけ、s1 を次へ進める。

`s1 = "abc"`、`s2 = "xaybzc"` のとき：

| s2 の文字 | 探している文字 | 結果 |
|---|---|---|
| x | a | 違う |
| a | a | 見つけた → 次は b |
| y | b | 違う |
| b | b | 見つけた → 次は c |
| z | c | 違う |
| c | c | 見つけた → 全部終わり |

**なんで？**

- **最後に `s1[i] == '\0'` を見るのは？** s1 を最後まで進められたら、全部見つかったということだから
- **`j++` が if の外にあるのは？** s2 は、見つかっても見つからなくても毎回進むから
- **wdmatch との違いは？** 判定は同じ。出すものが「s1」か「1 / 0」かの違いだけ
