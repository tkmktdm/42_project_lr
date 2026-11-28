# fizzbuzz（program / write）

## 問題文

```
Assignment name  : fizzbuzz
Expected files   : fizzbuzz.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that displays the numbers from 1 to 100, one per line.

For multiples of 3, display "fizz" instead of the number.
For multiples of 5, display "buzz" instead of the number.
For multiples of both 3 and 5, display "fizzbuzz" instead of the number.

Examples:

$> ./fizzbuzz | cat -e
1$
2$
fizz$
4$
buzz$
fizz$
7$
8$
fizz$
buzz$
11$
fizz$
13$
14$
fizzbuzz$
...
$>
```

### 日本語訳

1 から 100 までの数を1行に1つずつ表示するプログラムを書け。

3 の倍数のときは数の代わりに "fizz" を表示する。
5 の倍数のときは数の代わりに "buzz" を表示する。
3 と 5 両方の倍数のときは数の代わりに "fizzbuzz" を表示する。

## 解答

1〜100 を出力する。3の倍数は `fizz`、5の倍数は `buzz`、15の倍数は `fizzbuzz`。

```c
#include <unistd.h>

void	put_nbr(int n)
{
	char	c;

	if (n >= 10)
		put_nbr(n / 10);
	c = n % 10 + '0';
	write(1, &c, 1);
}

int	main(void)
{
	int	i;

	i = 1;
	while (i <= 100)
	{
		if (i % 15 == 0)
			write(1, "fizzbuzz", 8);
		else if (i % 3 == 0)
			write(1, "fizz", 4);
		else if (i % 5 == 0)
			write(1, "buzz", 4);
		else
			put_nbr(i);
		write(1, "\n", 1);
		i++;
	}
	return (0);
}
```
