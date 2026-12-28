# rostring（program / write）

## 問題文

```
Assignment name  : rostring
Expected files   : rostring.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays it after moving its first
word to the end, followed by a newline.

A word is a part of the string separated by spaces or tabs. In the output,
words are separated by exactly one space.

Only the first argument is used. If there are no arguments, display only a
newline.

Examples:

$> ./rostring "abc   def ghi" | cat -e
def ghi abc$
$> ./rostring "  hello world  " | cat -e
world hello$
$> ./rostring "one" | cat -e
one$
$> ./rostring | cat -e
$
$>
```

### 日本語訳

文字列を受け取り、最初の単語を最後に移動して表示し、最後に改行を出すプログラムを書け。

単語とは、スペースかタブで区切られた部分のこと。出力では単語をちょうどスペース1個で区切る。

使うのは1つ目の引数だけ。引数がなければ、改行だけを表示する。

## 解答

最初の単語を最後に移動する。単語はスペース1個で区切って出力する。
例: `"abc   def ghi"` → `def ghi abc`。引数が1個以上あれば argv[1] だけ処理する。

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
	int start;

	while (is_sp(s[i]))
		i++;
	start = i;
	while (s[i] && !is_sp(s[i]))
		i++;
	while (s[i])
	{
		if (is_sp(s[i]))
			i++;
		else
		{
			put_word(s, i);
			write(1, " ", 1);
			while (s[i] && !is_sp(s[i]))
				i++;
		}
	}
	put_word(s, start);
}

int	main(int ac, char **av)
{
	if (ac >= 2)
		solve(av[1]);
	write(1, "\n", 1);
	return (0);
}
```

## 解説

**考え方：** 1個目の単語の場所を覚えて飛ばす → 2個目からを「単語＋空白」で出す → 最後に1個目を出す。

`"abc  def ghi"` のとき：

| すること | ここまでの出力 |
|---|---|
| `abc` の場所を `start` に覚えて、飛ばす | （なし） |
| `def` と空白を出す | `def␣` |
| `ghi` と空白を出す | `def ghi␣` |
| 覚えておいた `abc` を出す | `def ghi abc` |

**なんで？**

- **ここだけ空白を「後」に出すのは？** 最後に必ず1個目の単語が来るので、空白が余らないから
- **単語が1個だけなら？** 途中の while では何も出ず、最後の `put_word` だけが動く。だから正しい
- **main が `ac >= 2` なのは？** この問題は、引数が何個あっても1つ目だけを処理するから
