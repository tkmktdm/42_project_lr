# snake_to_camel（program / write）

## 問題文

```
Assignment name  : snake_to_camel
Expected files   : snake_to_camel.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string in snake_case and displays it in
lowerCamelCase, followed by a newline.

Each underscore is removed and the letter after it is turned into uppercase.

If the number of arguments is not 1, display only a newline.

Examples:

$> ./snake_to_camel "here_is_a_snake_case_word" | cat -e
hereIsASnakeCaseWord$
$> ./snake_to_camel "hello_world" | cat -e
helloWorld$
$> ./snake_to_camel | cat -e
$
$>
```

### 日本語訳

snake_case の文字列を受け取り、lowerCamelCase にして表示し、最後に改行を出すプログラムを書け。

アンダースコアを取り除き、その次の文字を大文字にする。

引数が1個でなければ、改行だけを表示する。

## 解答

`here_is_a_snake_case_word` → `hereIsASnakeCaseWord`。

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
			if (*s == '_')
			{
				s++;
				c = *s;
				if (c >= 'a' && c <= 'z')
					c -= 32;
			}
			else
				c = *s;
			if (c)
				write(1, &c, 1);
			if (*s)
				s++;
		}
	}
	write(1, "\n", 1);
	return (0);
}
```
