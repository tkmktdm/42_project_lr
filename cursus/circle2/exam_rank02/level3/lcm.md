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
	unsigned int x = a;
	unsigned int y = b;
	unsigned int tmp;

	if (a == 0 || b == 0)
		return (0);
	while (y != 0)
	{
		tmp = x % y;
		x = y;
		y = tmp;
	}
	return (a / x * b);
}
```

ユークリッドの互除法で最大公約数 x を求め、`a / x * b` で計算する（先に割るのはオーバーフローを避けるため）。

## 解説

**考え方：** 最大公約数を求めてから、`a ÷ 最大公約数 × b` で最小公倍数にする。while の中は pgcd と同じ。

`lcm(4, 6)` のとき：

| x | y | 余り（x % y） |
|---|---|---|
| 4 | 6 | 4 |
| 6 | 4 | 2 |
| 4 | 2 | 0 |
| 2 | 0 | 終わり。最大公約数は 2 |

4 ÷ 2 × 6 = **12**

**なんで？**

- **`x` と `y` にコピーするのは？** while の中で値が変わる。最後の計算で元の `a` と `b` が必要だから
- **先に割るのは？** 先に掛けると、大きな数で unsigned int の範囲を超えることがあるから
- **0 を先に返すのは？** 問題文で「どちらかが 0 なら 0」と決まっている。0 で割るのも防げる
