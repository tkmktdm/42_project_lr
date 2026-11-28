# rot_13（program / write）

## 問題文

```
Assignment name  : rot_13
Expected files   : rot_13.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays it, replacing each letter
with the letter 13 positions after it in the alphabet, followed by a newline.

The alphabet wraps around: 'z' becomes 'm' and 'Z' becomes 'M'.
The case does not change. Other characters are displayed unchanged.

If the number of arguments is not 1, display only a newline.

Examples:

$> ./rot_13 "abc" | cat -e
nop$
$> ./rot_13 "My horse is Amazing." | cat -e
Zl ubefr vf Nznmvat.$
$> ./rot_13 | cat -e
$
$>
```

### 日本語訳

文字列を受け取り、各アルファベットを13文字後ろの文字に置き換えて表示し、最後に改行を出すプログラムを書け。

アルファベットは一周する：'z' は 'm'、'Z' は 'M' になる。
大文字・小文字は変わらない。それ以外の文字はそのまま表示する。

引数が1個でなければ、改行だけを表示する。

## 解答

アルファベットを13文字ずらす（z の次は a に戻る）。大文字・小文字は保つ。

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
				c = (c - 'a' + 13) % 26 + 'a';
			else if (c >= 'A' && c <= 'Z')
				c = (c - 'A' + 13) % 26 + 'A';
			write(1, &c, 1);
			s++;
		}
	}
	write(1, "\n", 1);
	return (0);
}
```
