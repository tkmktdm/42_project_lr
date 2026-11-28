# first_word（program / write）

## 問題文

```
Assignment name  : first_word
Expected files   : first_word.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays its first word, followed by
a newline.

A word is a part of the string separated by spaces, tabs, or the start/end
of the string.

If the number of arguments is not 1, display only a newline.

Examples:

$> ./first_word "FOR PONY" | cat -e
FOR$
$> ./first_word "   hello world  " | cat -e
hello$
$> ./first_word "   " | cat -e
$
$> ./first_word | cat -e
$
$> ./first_word "a" "b" | cat -e
$
$>
```

### 日本語訳

文字列を1つ受け取り、最初の単語を表示し、最後に改行を出すプログラムを書け。

単語とは、スペース・タブ・文字列の先頭/末尾で区切られた部分のこと。

引数が1個でなければ、改行だけを表示する。

## 解答

最初の単語を出力する。単語の区切りはスペースとタブ。引数が1個でなければ `\n`。

```c
#include <unistd.h>

int	main(int argc, char **argv)
{
	int	i;

	i = 0;
	if (argc == 2)
	{
		while (argv[1][i] == ' ' || argv[1][i] == '\t')
			i++;
		while (argv[1][i] && argv[1][i] != ' ' && argv[1][i] != '\t')
			write(1, &argv[1][i++], 1);
	}
	write(1, "\n", 1);
	return (0);
}
```
