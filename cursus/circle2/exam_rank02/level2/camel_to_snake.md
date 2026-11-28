# camel_to_snake（program / write）

## 問題文

```
Assignment name  : camel_to_snake
Expected files   : camel_to_snake.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string in lowerCamelCase and displays it in
snake_case, followed by a newline.

Each uppercase letter is replaced by an underscore followed by the same letter
in lowercase.

If the number of arguments is not 1, display only a newline.

Examples:

$> ./camel_to_snake "hereIsACamelCaseWord" | cat -e
here_is_a_camel_case_word$
$> ./camel_to_snake "helloWorld" | cat -e
hello_world$
$> ./camel_to_snake | cat -e
$
$>
```

### 日本語訳

lowerCamelCase の文字列を受け取り、snake_case にして表示し、最後に改行を出すプログラムを書け。

大文字は「アンダースコア + その文字の小文字」に置き換える。

引数が1個でなければ、改行だけを表示する。

## 解答

`hereIsACamelCase` → `here_is_a_camel_case`。大文字を `_` + 小文字に置き換える。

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
			if (c >= 'A' && c <= 'Z')
			{
				write(1, "_", 1);
				c += 32;
			}
			write(1, &c, 1);
			s++;
		}
	}
	write(1, "\n", 1);
	return (0);
}
```
