# alpha_mirror（program / write）

## 問題文

```
Assignment name  : alpha_mirror
Expected files   : alpha_mirror.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays it, replacing each letter
with its mirror letter in the alphabet, followed by a newline.

'a' becomes 'z', 'b' becomes 'y', ... 'z' becomes 'a'.
'A' becomes 'Z', 'B' becomes 'Y', ... 'Z' becomes 'A'.
The case does not change. Other characters are displayed unchanged.

If the number of arguments is not 1, display only a newline.

Examples:

$> ./alpha_mirror "abc" | cat -e
zyx$
$> ./alpha_mirror "My horse is Amazing." | cat -e
Nb slihv rh Znzarmt.$
$> ./alpha_mirror | cat -e
$
$>
```

### 日本語訳

文字列を受け取り、各アルファベットを反対側の文字に置き換えて表示し、最後に改行を出すプログラムを書け。

'a' は 'z'、'b' は 'y' … 'z' は 'a' になる。大文字も同じ。
大文字・小文字は変わらない。それ以外の文字はそのまま表示する。

引数が1個でなければ、改行だけを表示する。

## 解答

アルファベットを反対側の文字に変える（a↔z, b↔y, … 大文字も同じ）。

```c
#include <unistd.h>

int	main(int argc, char **argv)
{
	char	*s;
	char	c;

	if (argc == 2)
	{
		s = argv[1];
		while (*s)
		{
			c = *s;
			if (c >= 'a' && c <= 'z')
				c = 'z' - (c - 'a');
			else if (c >= 'A' && c <= 'Z')
				c = 'Z' - (c - 'A');
			write(1, &c, 1);
			s++;
		}
	}
	write(1, "\n", 1);
	return (0);
}
```
