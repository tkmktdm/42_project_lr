# repeat_alpha（program / write）

## 問題文

```
Assignment name  : repeat_alpha
Expected files   : repeat_alpha.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays it, repeating each letter as
many times as its position in the alphabet, followed by a newline.

'a' becomes 'a', 'b' becomes 'bb', 'e' becomes 'eeeee', and so on.
Uppercase letters work the same way, and the case does not change.
Other characters are displayed unchanged.

If the number of arguments is not 1, display only a newline.

Examples:

$> ./repeat_alpha "abc" | cat -e
abbccc$
$> ./repeat_alpha "Hi 42!" | cat -e
HHHHHHHHiiiiiiiii 42!$
$> ./repeat_alpha | cat -e
$
$>
```

### 日本語訳

文字列を受け取り、各アルファベットをアルファベット順の番号の回数だけ繰り返して表示し、最後に改行を出すプログラムを書け。

'a' は 'a'、'b' は 'bb'、'e' は 'eeeee' になる。
大文字も同じで、大文字・小文字は変わらない。
それ以外の文字はそのまま表示する。

引数が1個でなければ、改行だけを表示する。

## 解答

アルファベットをその順番の回数だけ出力する（a=1回, b=2回 … 大文字も同じ）。それ以外の文字はそのまま。

```c
#include <unistd.h>

int	main(int argc, char **argv)
{
	int		i;
	int		n;
	char	*s;

	if (argc == 2)
	{
		s = argv[1];
		i = 0;
		while (s[i])
		{
			n = 1;
			if (s[i] >= 'a' && s[i] <= 'z')
				n = s[i] - 'a' + 1;
			else if (s[i] >= 'A' && s[i] <= 'Z')
				n = s[i] - 'A' + 1;
			while (n--)
				write(1, &s[i], 1);
			i++;
		}
	}
	write(1, "\n", 1);
	return (0);
}
```
