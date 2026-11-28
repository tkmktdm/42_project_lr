# last_word（program / write）

## 問題文

```
Assignment name  : last_word
Expected files   : last_word.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays its last word, followed by a
newline.

A word is a part of the string separated by spaces, tabs, or the start/end
of the string.

If the number of arguments is not 1, display only a newline.

Examples:

$> ./last_word "FOR PONY" | cat -e
PONY$
$> ./last_word "this is the end  " | cat -e
end$
$> ./last_word "   " | cat -e
$
$> ./last_word | cat -e
$
$>
```

### 日本語訳

文字列を1つ受け取り、最後の単語を表示し、最後に改行を出すプログラムを書け。

単語とは、スペース・タブ・文字列の先頭/末尾で区切られた部分のこと。

引数が1個でなければ、改行だけを表示する。

## 解答

最後の単語を出力する（区切りはスペースとタブ。末尾に空白があってもよい）。

```c
#include <unistd.h>

int	main(int argc, char **argv)
{
	char	*s;
	int		i;

	if (argc == 2)
	{
		s = argv[1];
		i = 0;
		while (s[i])
			i++;
		i--;
		while (i >= 0 && (s[i] == ' ' || s[i] == '\t'))
			i--;
		while (i >= 0 && s[i] != ' ' && s[i] != '\t')
			i--;
		i++;
		while (s[i] && s[i] != ' ' && s[i] != '\t')
			write(1, &s[i++], 1);
	}
	write(1, "\n", 1);
	return (0);
}
```
