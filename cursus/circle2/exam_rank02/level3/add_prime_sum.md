# add_prime_sum（program / write, exit）

## 問題文

```
Assignment name  : add_prime_sum
Expected files   : add_prime_sum.c
Allowed functions: write, exit
--------------------------------------------------------------------------------

Write a program that takes a positive integer and displays the sum of all
prime numbers less than or equal to it, followed by a newline.

If the number of arguments is not 1, or if the number is not positive, display
0 followed by a newline.

Examples:

$> ./add_prime_sum "5" | cat -e
10$
$> ./add_prime_sum "7" | cat -e
17$
$> ./add_prime_sum "-3" | cat -e
0$
$> ./add_prime_sum | cat -e
0$
$>
```

### 日本語訳

正の整数を受け取り、その数以下のすべての素数の合計を表示し、最後に改行を出すプログラムを書け。

引数が1個でない、またはその数が正でなければ、0 と改行を表示する。

## 解答

正の整数 n を受け取り、n 以下の素数の合計を出力する。引数が1個でない、または n が正でなければ `0`。

```c
#include <unistd.h>

int	ft_atoi(char *s)
{
	int	n;
	int	sign;

	n = 0;
	sign = 1;
	if (*s == '-')
	{
		sign = -1;
		s++;
	}
	while (*s >= '0' && *s <= '9')
		n = n * 10 + (*s++ - '0');
	return (n * sign);
}

void	put_nbr(int n)
{
	char	c;

	if (n >= 10)
		put_nbr(n / 10);
	c = n % 10 + '0';
	write(1, &c, 1);
}

int	is_prime(int n)
{
	int	i;

	if (n < 2)
		return (0);
	i = 2;
	while (i * i <= n)
	{
		if (n % i == 0)
			return (0);
		i++;
	}
	return (1);
}

int	main(int argc, char **argv)
{
	int	n;
	int	sum;

	sum = 0;
	if (argc == 2)
	{
		n = ft_atoi(argv[1]);
		while (n > 0)
		{
			if (is_prime(n))
				sum += n;
			n--;
		}
	}
	put_nbr(sum);
	write(1, "\n", 1);
	return (0);
}
```
