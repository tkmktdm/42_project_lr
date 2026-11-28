# rstr_capitalizer（program / write）

## 問題文

```
Assignment name  : rstr_capitalizer
Expected files   : rstr_capitalizer.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes one or more strings. For each argument, it puts the
last letter of each word in uppercase and all other letters in lowercase, then
displays the result followed by a newline.

A word is a part of the string separated by spaces or tabs.

If there are no arguments, display only a newline.

Examples:

$> ./rstr_capitalizer "hello WORLD" | cat -e
hellO worlD$
$> ./rstr_capitalizer "a FiRSt LiTTlE TESt" "second" | cat -e
A firsT littlE tesT$
seconD$
$> ./rstr_capitalizer | cat -e
$
$>
```

### 日本語訳

1つ以上の文字列を受け取るプログラムを書け。引数ごとに、各単語の最後の文字を大文字に、それ以外の文字を小文字にして表示し、改行を出す。

単語とは、スペースかタブで区切られた部分のこと。

引数がなければ、改行だけを表示する。

## 解答

各単語の**最後の文字**を大文字、それ以外を小文字にする。引数は複数あり、1つ出力するごとに `\n`。引数なしなら `\n`。

```c
#include <unistd.h>

int	is_space(char c)
{
	return (c == ' ' || c == '\t' || c == '\0');
}

int	main(int argc, char **argv)
{
	int		k;
	int		i;
	char	c;

	if (argc == 1)
		write(1, "\n", 1);
	k = 1;
	while (k < argc)
	{
		i = 0;
		while (argv[k][i])
		{
			c = argv[k][i];
			if (c >= 'A' && c <= 'Z')
				c += 32;
			if (c >= 'a' && c <= 'z' && is_space(argv[k][i + 1]))
				c -= 32;
			write(1, &c, 1);
			i++;
		}
		write(1, "\n", 1);
		k++;
	}
	return (0);
}
```
