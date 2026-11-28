# inter（program / write）

## 問題文

```
Assignment name  : inter
Expected files   : inter.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes two strings and displays, without duplicates, the
characters that appear in both strings, in the order they appear in the first
string, followed by a newline.

If the number of arguments is not 2, display only a newline.

Examples:

$> ./inter "hello" "world" | cat -e
lo$
$> ./inter "programming" "gaming" | cat -e
gamin$
$> ./inter | cat -e
$
$>
```

### 日本語訳

2つの文字列を受け取り、両方に出てくる文字を、1つ目の文字列での順番で、重複なしに表示し、最後に改行を出すプログラムを書け。

引数が2個でなければ、改行だけを表示する。

## 解答

`./inter s1 s2` — 両方に含まれる文字を、s1 に出てくる順で重複なしに出力する。

256 個のフラグ配列を使うのが定石。

```c
#include <unistd.h>

int	main(int argc, char **argv)
{
	int				in_s2[256] = {0};
	int				done[256] = {0};
	unsigned char	*s;

	if (argc == 3)
	{
		s = (unsigned char *)argv[2];
		while (*s)
			in_s2[*s++] = 1;
		s = (unsigned char *)argv[1];
		while (*s)
		{
			if (in_s2[*s] && !done[*s])
			{
				write(1, s, 1);
				done[*s] = 1;
			}
			s++;
		}
	}
	write(1, "\n", 1);
	return (0);
}
```
