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

int	main(int argc, char **argv)
{
	char	*s;
	char	*first;
	int		flen;
	int		printed;

	if (argc >= 2)
	{
		s = argv[1];
		while (is_sp(*s))
			s++;
		first = s;
		flen = 0;
		while (s[flen] && !is_sp(s[flen]))
			flen++;
		s += flen;
		printed = 0;
		while (*s)
		{
			while (is_sp(*s))
				s++;
			if (!*s)
				break ;
			if (printed)
				write(1, " ", 1);
			while (*s && !is_sp(*s))
				write(1, s++, 1);
			printed = 1;
		}
		if (printed && flen)
			write(1, " ", 1);
		write(1, first, flen);
	}
	write(1, "\n", 1);
	return (0);
}
```
