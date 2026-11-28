# expand_str（program / write）

## 問題文

```
Assignment name  : expand_str
Expected files   : expand_str.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays it with exactly three spaces
between words, and no spaces or tabs at the beginning or at the end, followed
by a newline.

A word is a part of the string separated by spaces or tabs.

If the number of arguments is not 1, or if there are no words, display only a
newline.

Examples:

$> ./expand_str "  See Jack   run  " | cat -e
See   Jack   run$
$> ./expand_str | cat -e
$
$>
```

### 日本語訳

文字列を受け取り、単語の間をちょうどスペース3個にし、先頭と末尾にスペースやタブを付けずに表示し、最後に改行を出すプログラムを書け。

単語とは、スペースかタブで区切られた部分のこと。

引数が1個でない、または単語がなければ、改行だけを表示する。

## 解答

epur_str と同じで、区切りがスペース **3 個**になる。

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
				write(1, "   ", 3);
			while (*s && *s != ' ' && *s != '\t')
				write(1, s++, 1);
			first = 0;
		}
	}
	write(1, "\n", 1);
	return (0);
}
```
