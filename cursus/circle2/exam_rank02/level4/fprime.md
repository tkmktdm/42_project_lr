# fprime（program / printf, atoi）

## 問題文

```
Assignment name  : fprime
Expected files   : fprime.c
Allowed functions: printf, atoi
--------------------------------------------------------------------------------

Write a program that takes a positive int and displays its prime factors in
ascending order, separated by '*', followed by a newline.

If the number is 1, display 1.

If the number of arguments is not 1, display only a newline.

The input, when there is one, is always valid.

Examples:

$> ./fprime "225225" | cat -e
3*3*5*5*7*11*13$
$> ./fprime "42" | cat -e
2*3*7$
$> ./fprime "9539" | cat -e
9539$
$> ./fprime "1" | cat -e
1$
$> ./fprime | cat -e
$
$>
```

### 日本語訳

正の int を受け取り、その素因数を小さい順に '*' でつないで表示し、最後に改行を出すプログラムを書け。

数が 1 なら 1 を表示する。

引数が1個でなければ、改行だけを表示する。

引数がある場合、入力は常に正しい。

## 解答

正の整数を素因数分解して `*` でつなげて出力する。例: `225225` → `3*3*5*5*7*11*13`、`1` → `1`。

```c
#include <stdio.h>
#include <stdlib.h>

int	main(int ac, char **av)
{
	int n;
	int p = 2;

	if (ac == 2)
	{
		n = atoi(av[1]);
		if (n == 1)
			printf("1");
		while (n > 1)
		{
			if (n % p == 0)
			{
				printf("%d", p);
				n = n / p;
				if (n > 1)
					printf("*");
			}
			else
				p++;
		}
	}
	printf("\n");
	return (0);
}
```

## 解説

**考え方：** 小さい数から順に割ってみる。割れたら出して、もう一度同じ数で試す。割れなければ次の数へ。

`42` のとき：

| n | p | 割れる？ | 出力 |
|---|---|---|---|
| 42 | 2 | はい → n = 21 | `2*` |
| 21 | 2 | いいえ → p = 3 | |
| 21 | 3 | はい → n = 7 | `3*` |
| 7 | 3〜6 | いいえ → p を増やす | |
| 7 | 7 | はい → n = 1 | `7` |

出力は `2*3*7`。

**なんで？**

- **素数かどうかを調べなくていいのは？** 小さい順に割り切っているから。4 で試すころには、2 では割れなくなっている
- **割れたとき `p` を増やさないのは？** 12 = 2*2*3 のように、同じ数で何回も割れるから
- **`if (n > 1)` は？** まだ続きがあるときだけ `*` を出すため
- **1 だけ特別なのは？** while に入らず、何も出ないから
