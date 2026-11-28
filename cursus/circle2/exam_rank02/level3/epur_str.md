# epur_str（program / write）

## 問題文

```
Assignment name  : epur_str
Expected files   : epur_str.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays it with exactly one space
between words, and no spaces or tabs at the beginning or at the end, followed
by a newline.

A word is a part of the string separated by spaces or tabs.

If the number of arguments is not 1, or if there are no words, display only a
newline.

Examples:

$> ./epur_str "  See Jack   run  " | cat -e
See Jack run$
$> ./epur_str "\thello\t world" | cat -e
hello world$
$> ./epur_str | cat -e
$
$>
```

### 日本語訳

文字列を受け取り、単語の間をちょうどスペース1個にし、先頭と末尾にスペースやタブを付けずに表示し、最後に改行を出すプログラムを書け。

単語とは、スペースかタブで区切られた部分のこと。

引数が1個でない、または単語がなければ、改行だけを表示する。

## 解答

単語の間をスペース1個にし、先頭と末尾の空白を消す（空白はスペースとタブ）。

```c
#include <unistd.h>

int	main(int argc, char **argv)
{
	char	*s;
	int		first;

	if (argc == 2)
	{
		s = argv[1];
		first = 1;
		while (*s)
		{
			while (*s == ' ' || *s == '\t')
				s++;
			if (!*s)
				break ;
			if (!first)
				write(1, " ", 1);
			while (*s && *s != ' ' && *s != '\t')
				write(1, s++, 1);
			first = 0;
		}
	}
	write(1, "\n", 1);
	return (0);
}
```

「単語の前に区切りを出す（最初の単語を除く）」と考えると、末尾に余計な空白が出ない。
