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

void	put_nbr(int n)
{
	char c;

	if (n >= 10)
		put_nbr(n / 10);
	c = n % 10 + '0';
	write(1, &c, 1);
}

int	ft_atoi(const char *str)
{
	int i = 0;
	int sign = 1;
	int res = 0;

	while (str[i] == ' ' || (str[i] >= 9 && str[i] <= 13))
		i++;
	if (str[i] == '-' || str[i] == '+')
	{
		if (str[i] == '-')
			sign = -1;
		i++;
	}
	while (str[i] >= '0' && str[i] <= '9')
	{
		res = res * 10 + (str[i] - '0');
		i++;
	}
	return (res * sign);
}

int	is_prime(int n)
{
	int i = 2;

	if (n < 2)
		return (0);
	while (i <= n / i)
	{
		if (n % i == 0)
			return (0);
		i++;
	}
	return (1);
}

int	main(int ac, char **av)
{
	int n = 0;
	int sum = 0;

	if (ac == 2)
		n = ft_atoi(av[1]);
	while (n > 0)
	{
		if (is_prime(n))
			sum = sum + n;
		n--;
	}
	put_nbr(sum);
	write(1, "\n", 1);
	return (0);
}
```

## 解説

**考え方：** n から 1 まで1ずつ減らし、素数だけ足す。

`5` のとき：

| n | 素数？ | sum |
|---|---|---|
| 5 | はい | 5 |
| 4 | いいえ（2で割れる） | 5 |
| 3 | はい | 8 |
| 2 | はい | 10 |
| 1 | いいえ | 10 |

**なんで？**

- **`is_prime` は何をしている？** 2 から順に割ってみて、1回でも割り切れたら素数ではない
- **`i <= n / i` は？** `i * i <= n` と同じ意味。そこまで割れなければ、その先でも割れない。難しければ `i < n` でも答えは同じ（遅くなるだけ）
- **引数が違うとき 0 が出るのは？** `n` が 0 のままなので while に入らず、`sum` の 0 がそのまま出る
