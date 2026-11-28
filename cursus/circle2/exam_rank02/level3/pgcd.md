# pgcd（program / printf, atoi, malloc, free）

## 問題文

```
Assignment name  : pgcd
Expected files   : pgcd.c
Allowed functions: printf, atoi, malloc, free
--------------------------------------------------------------------------------

Write a program that takes two strings representing strictly positive
integers, and displays their greatest common divisor, followed by a newline.

If the number of arguments is not 2, display only a newline.

Examples:

$> ./pgcd "42" "10" | cat -e
2$
$> ./pgcd "14" "77" | cat -e
7$
$> ./pgcd | cat -e
$
$>
```

### 日本語訳

1以上の整数を表す2つの文字列を受け取り、最大公約数を表示し、最後に改行を出すプログラムを書け。

引数が2個でなければ、改行だけを表示する。

## 解答

2つの正の整数の最大公約数を出力する。引数が2個でなければ `\n`。

```c
#include <stdio.h>
#include <stdlib.h>

int	main(int argc, char **argv)
{
	int	a;
	int	b;
	int	t;

	if (argc == 3)
	{
		a = atoi(argv[1]);
		b = atoi(argv[2]);
		while (b)
		{
			t = a % b;
			a = b;
			b = t;
		}
		printf("%d", a);
	}
	printf("\n");
	return (0);
}
```
