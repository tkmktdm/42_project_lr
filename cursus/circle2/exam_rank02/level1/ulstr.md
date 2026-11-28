# ulstr（program / write）

## 問題文

```
Assignment name  : ulstr
Expected files   : ulstr.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays it with every lowercase
letter turned into uppercase and every uppercase letter turned into lowercase,
followed by a newline. Other characters are displayed unchanged.

If the number of arguments is not 1, display only a newline.

Examples:

$> ./ulstr "Hello World 42" | cat -e
hELLO wORLD 42$
$> ./ulstr | cat -e
$
$>
```

### 日本語訳

文字列を受け取り、小文字を大文字に、大文字を小文字に変えて表示し、最後に改行を出すプログラムを書け。それ以外の文字はそのまま表示する。

引数が1個でなければ、改行だけを表示する。

## 解答

大文字と小文字を入れ替える。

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
				c -= 32;
			else if (c >= 'A' && c <= 'Z')
				c += 32;
			write(1, &c, 1);
			s++;
		}
	}
	write(1, "\n", 1);
	return (0);
}
```
