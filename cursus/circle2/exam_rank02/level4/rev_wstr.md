# rev_wstr（program / write）

## 問題文

```
Assignment name  : rev_wstr
Expected files   : rev_wstr.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays its words in reverse order,
separated by one space, followed by a newline.

A word is a part of the string separated by spaces or tabs.

If the number of arguments is not 1, display only a newline.

Examples:

$> ./rev_wstr "one two three" | cat -e
three two one$
$> ./rev_wstr "  hello   world " | cat -e
world hello$
$> ./rev_wstr | cat -e
$
$>
```

### 日本語訳

文字列を受け取り、単語を逆の順番にしてスペース1個で区切って表示し、最後に改行を出すプログラムを書け。

単語とは、スペースかタブで区切られた部分のこと。

引数が1個でなければ、改行だけを表示する。

## 解答

単語の順番を逆にして、スペース1個で区切って出力する。

```c
#include <unistd.h>

int	is_sp(char c)
{
	return (c == ' ' || c == '\t');
}

void	put_word(char *s, int i)
{
	while (s[i] && !is_sp(s[i]))
	{
		write(1, &s[i], 1);
		i++;
	}
}

void	solve(char *s)
{
	int i = 0;
	int first = 1;

	while (s[i])
		i++;
	i--;
	while (i >= 0)
	{
		if (is_sp(s[i]))
			i--;
		else
		{
			if (!first)
				write(1, " ", 1);
			first = 0;
			while (i >= 0 && !is_sp(s[i]))
				i--;
			put_word(s, i + 1);
		}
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

**考え方：** 後ろから見る。単語を見つけたら先頭まで戻り、そこから前向きに出す。

`"ab cd"` のとき：

| i の位置 | すること | ここまでの出力 |
|---|---|---|
| `d` | 空白まで戻る → `cd` を出す | `cd` |
| 空白 | 戻るだけ | `cd` |
| `b` | 先頭より前まで戻る → 空白と `ab` を出す | `cd ab` |

**なんで？**

- **`put_word(s, i + 1)` の + 1 は？** 戻りすぎて空白（または -1）で止まっているから。1つ右が単語の先頭
- **条件に `i >= 0` が要るのは？** 最初の単語の前には空白がなく、止まる場所がないから
- **epur_str との違いは？** 進む向きだけ。`first` で空白を出す所は同じ
