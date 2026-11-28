# rotone（program / write）

## 問題文

```
Assignment name  : rotone
Expected files   : rotone.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays it, replacing each letter
with the next letter in the alphabet, followed by a newline.

The alphabet wraps around: 'z' becomes 'a' and 'Z' becomes 'A'.
The case does not change. Other characters are displayed unchanged.

If the number of arguments is not 1, display only a newline.

Examples:

$> ./rotone "abc" | cat -e
bcd$
$> ./rotone "Zaz is here" | cat -e
Aba jt ifsf$
$> ./rotone | cat -e
$
$>
```

### 日本語訳

文字列を受け取り、各アルファベットを次の文字に置き換えて表示し、最後に改行を出すプログラムを書け。

アルファベットは一周する：'z' は 'a'、'Z' は 'A' になる。
大文字・小文字は変わらない。それ以外の文字はそのまま表示する。

引数が1個でなければ、改行だけを表示する。

## 解答

rot_13 と同じ形で、ずらす量が 1。上のコードの `13` を `1` に変えるだけ。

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
				c = (c - 'a' + 1) % 26 + 'a';
			else if (c >= 'A' && c <= 'Z')
				c = (c - 'A' + 1) % 26 + 'A';
			write(1, &c, 1);
			s++;
		}
	}
	write(1, "\n", 1);
	return (0);
}
```
