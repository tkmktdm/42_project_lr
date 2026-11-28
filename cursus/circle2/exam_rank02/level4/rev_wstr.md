# rev_wstr（program / write）

## 問題文

```
Assignment name  : rev_wstr
Expected files   : rev_wstr.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays its words in reverse order,
separated by one space, followed by a newline.

A word is a part of the string separated by spaces or tabs.

If the number of arguments is not 1, display only a newline.

Examples:

$> ./rev_wstr "one two three" | cat -e
three two one$
$> ./rev_wstr "  hello   world " | cat -e
world hello$
$> ./rev_wstr | cat -e
$
$>
```

### 日本語訳

文字列を受け取り、単語を逆の順番にしてスペース1個で区切って表示し、最後に改行を出すプログラムを書け。

単語とは、スペースかタブで区切られた部分のこと。

引数が1個でなければ、改行だけを表示する。

## 解答

単語の順番を逆にして、スペース1個で区切って出力する。

```c
#include <unistd.h>

int	is_sp(char c)
{
	return (c == ' ' || c == '\t');
}

int	main(int argc, char **argv)
{
	char	*s;
	int		i;
	int		end;
	int		first;

	if (argc == 2)
	{
		s = argv[1];
		i = 0;
		while (s[i])
			i++;
		first = 1;
		while (--i >= 0)
		{
			if (is_sp(s[i]))
				continue ;
			end = i;
			while (i > 0 && !is_sp(s[i - 1]))
				i--;
			if (!first)
				write(1, " ", 1);
			write(1, &s[i], end - i + 1);
			first = 0;
		}
	}
	write(1, "\n", 1);
	return (0);
}
```

後ろから見て、単語の末尾を見つけたらその単語の先頭まで戻り、まとめて write する。
