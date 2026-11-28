# search_and_replace（program / write）

## 問題文

```
Assignment name  : search_and_replace
Expected files   : search_and_replace.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes 3 arguments: a string, a character to find, and a
character to replace it with. It displays the string with every occurrence of
the second argument replaced by the third, followed by a newline.

If the number of arguments is not 3, or if the second or third argument is not
exactly one character, display only a newline.

If the character is not found, display the string unchanged.

Examples:

$> ./search_and_replace "Papache est un sabre" "a" "o" | cat -e
Popoche est un sobre$
$> ./search_and_replace "zaz" "art" "zul" | cat -e
$
$> ./search_and_replace "hello" "x" "y" | cat -e
hello$
$> ./search_and_replace | cat -e
$
$>
```

### 日本語訳

3つの引数（文字列・探す文字・置き換える文字）を受け取るプログラムを書け。文字列の中の2つ目の引数の文字をすべて3つ目の引数の文字に置き換えて表示し、最後に改行を出す。

引数が3個でない、または2つ目か3つ目の引数がちょうど1文字でなければ、改行だけを表示する。

探す文字が見つからなければ、文字列をそのまま表示する。

## 解答

`./search_and_replace "str" "a" "b"` — str の中の文字 a を b に置き換えて出力する。
引数が3個でない場合、または 2番目・3番目の引数が1文字でない場合は `\n` だけ出力する。

```c
#include <unistd.h>

int	main(int argc, char **argv)
{
	char	*s;

	if (argc == 4 && argv[2][0] && !argv[2][1] && argv[3][0] && !argv[3][1])
	{
		s = argv[1];
		while (*s)
		{
			if (*s == argv[2][0])
				write(1, &argv[3][0], 1);
			else
				write(1, s, 1);
			s++;
		}
	}
	write(1, "\n", 1);
	return (0);
}
```
