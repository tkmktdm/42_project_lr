# lcm（function）

## 問題文

```
Assignment name  : lcm
Expected files   : lcm.c
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that takes two unsigned ints and returns their lowest common
multiple: the smallest positive number divisible by both.

If either number is 0, return 0.

Your function must be declared as follows:

unsigned int	lcm(unsigned int a, unsigned int b);
```

### 日本語訳

2つの unsigned int を受け取り、最小公倍数（両方で割り切れる一番小さい正の数）を返す関数を書け。

どちらかが 0 なら 0 を返す。

## 解答

`unsigned int lcm(unsigned int a, unsigned int b);` — 最小公倍数。どちらかが 0 なら 0。

```c
unsigned int	lcm(unsigned int a, unsigned int b)
{
	unsigned int	x;
	unsigned int	y;
	unsigned int	t;

	if (a == 0 || b == 0)
		return (0);
	x = a;
	y = b;
	while (y)
	{
		t = x % y;
		x = y;
		y = t;
	}
	return (a / x * b);
}
```

ユークリッドの互除法で最大公約数 x を求め、`a / x * b` で計算する（先に割るのはオーバーフローを避けるため）。
